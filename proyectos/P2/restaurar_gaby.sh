#!/usr/bin/env bash
# restaurar_gaby.sh — restaura el respaldo de Gaby (Acer rojita / MX Linux)
#
# Uso:
#   ./restaurar_gaby.sh /ruta/a/backupGABY
#
# Ejemplo (NV3 tenochtitlan montado):
#   ./restaurar_gaby.sh /media/gaby/tenochtitlan/backupGABY
#
# Idempotente: usa rsync y NUNCA borra nada en el destino. Se puede re-ejecutar.
# Los documentos se copian byte a byte, en su formato original, para conservar
# compatibilidad total con Windows 7/10/11 (.doc/.docx/.xls/.xlsx/.ppt/.pptx/.pps/.xlsb).
set -uo pipefail

SRC="${1:-}"
if [ -z "$SRC" ]; then
    echo "uso: $0 /ruta/a/backupGABY" >&2
    exit 2
fi
if [ ! -d "$SRC/RESPALDO-MGCS" ]; then
    echo "ERROR: no encuentro '$SRC/RESPALDO-MGCS'." >&2
    echo "Verifica que el NV3 esté montado y que la ruta apunte a .../backupGABY" >&2
    exit 1
fi

DOCS="$(xdg-user-dir DOCUMENTS 2>/dev/null)"
[ -z "$DOCS" ] && DOCS="$HOME/Documentos"
STAGE="$DOCS/_perfil_restaurado"

echo "==============================================================="
echo " Restauración de respaldo Gaby"
echo " Origen : $SRC"
echo " Destino: $DOCS"
echo "==============================================================="

# 1. Datos principales (formatos Office intactos)
echo
echo ">> [1/8] Copiando RESPALDO-MGCS (60 GB) ..."
mkdir -p "$DOCS/RESPALDO-MGCS"
rsync -rtv --info=progress2 "$SRC/RESPALDO-MGCS/" "$DOCS/RESPALDO-MGCS/" || {
    echo "ERROR: rsync de RESPALDO-MGCS falló." >&2; exit 1; }

# 2. Extras de perfil a staging
echo
echo ">> [2/8] Copiando extras de perfil a $STAGE ..."
mkdir -p "$STAGE"
rsync -rtv "$SRC/00_METADATA/extras_perfil/perfil/" "$STAGE/" || {
    echo "ERROR: rsync de extras_perfil falló." >&2; exit 1; }
[ -f "$SRC/LEEME.md" ] && cp -v "$SRC/LEEME.md" "$STAGE/" || true

# 3. Autorecover de Office -> _autorecover (.asd -> .docx, OOXML)
echo
echo ">> [3/8] Recuperando autorecover de Office ..."
AUTO="$STAGE/_autorecover"
mkdir -p "$AUTO"
find "$STAGE" -type f -iname '*.asd' -print0 | while IFS= read -r -d '' f; do
    rel="${f#"$STAGE"/}"
    out="$AUTO/${rel%.*}.docx"
    mkdir -p "$(dirname "$out")"
    cp -v "$f" "$out"
done
find "$STAGE" -type f \( -iname '*.xlsb' -o -iname '*autosaved*.ppt' -o -iname '*unsaved*.ppt' \) \
    -print0 | while IFS= read -r -d '' f; do
    cp -v "$f" "$AUTO/" || true
done

# 4. Chat.txt
echo
echo ">> [4/8] Copiando Chat.txt ..."
[ -f "$STAGE/Chat.txt" ] && cp -v "$STAGE/Chat.txt" "$DOCS/" || echo "   (no hay Chat.txt)"

# 5. Chrome Bookmarks (JSON) -> HTML importable en Firefox
echo
echo ">> [5/8] Convirtiendo marcadores de Chrome a HTML (Firefox) ..."
if [ -f "$STAGE/Chrome/Bookmarks" ]; then
    python3 - "$STAGE/Chrome/Bookmarks" "$STAGE/marcadores_chrome.html" <<'PY'
import json, html, sys
src, out = sys.argv[1], sys.argv[2]
data = json.load(open(src, encoding="utf-8"))
lines = ['<!DOCTYPE NETSCAPE-Bookmark-file-1>',
         '<META HTTP-EQUIV="Content-Type" CONTENT="text/html; charset=UTF-8">',
         '<TITLE>Bookmarks</TITLE>', '<H1>Bookmarks</H1>', '<DL><p>']
def walk(node, depth):
    ind = '    ' * depth
    t = node.get('type')
    if t == 'folder':
        lines.append(f'{ind}<DT><H3>{html.escape(node.get("name",""))}</H3>')
        lines.append(f'{ind}<DL><p>')
        for c in node.get('children', []):
            walk(c, depth + 1)
        lines.append(f'{ind}</DL><p>')
    elif t == 'url':
        lines.append(f'{ind}<DT><A HREF="{html.escape(node.get("url",""))}">'
                     f'{html.escape(node.get("name",""))}</A>')
roots = data.get('roots', {})
for key in ('bookmark_bar', 'other', 'synced'):
    if key in roots:
        walk(roots[key], 1)
lines.append('</DL><p>')
open(out, 'w', encoding='utf-8').write('\n'.join(lines) + '\n')
print("   -> %s" % out)
PY
else
    echo "   (no hay Chrome/Bookmarks)"
fi

# 6. Contacto Windows -> vCard
echo
echo ">> [6/8] Convirtiendo contacto a vCard ..."
if [ -f "$STAGE/Contacts/GABY.contact" ]; then
    python3 - "$STAGE/Contacts/GABY.contact" "$STAGE/contactos.vcf" <<'PY'
import re, html, sys
src, out = sys.argv[1], sys.argv[2]
txt = open(src, encoding="utf-8", errors="replace").read()
m = re.search(r'<c:FormattedName>(.*?)</c:FormattedName>', txt, re.S)
name = html.unescape(m.group(1).strip()) if m else "Contacto"
open(out, "w", encoding="utf-8").write(
    "BEGIN:VCARD\nVERSION:3.0\nFN:%s\nN:%s;;;;\nEND:VCARD\n" % (name, name))
print("   -> %s (%s)" % (out, name))
PY
else
    echo "   (no hay GABY.contact)"
fi

# 7. Conteo origen vs destino
echo
echo ">> [7/8] Verificando conteo de archivos ..."
SRC_N=$(find "$SRC/RESPALDO-MGCS" -type f 2>/dev/null | wc -l)
DST_N=$(find "$DOCS/RESPALDO-MGCS" -type f 2>/dev/null | wc -l)
echo "   Origen : $SRC_N archivos"
echo "   Destino: $DST_N archivos"
if [ "$SRC_N" -eq "$DST_N" ]; then
    echo "   OK: conteo coincide."
else
    echo "   AVISO: los conteos difieren (revisa el rsync)."
fi

# 8. TODO.md
echo
echo ">> [8/8] Escribiendo checklist de pendientes manuales ..."
cat > "$STAGE/TODO.md" <<'EOF'
# Pendientes manuales — restauración Gaby (rojita)

Los documentos ya están en `~/Documentos/RESPALDO-MGCS/` en su formato original.

## Compatibilidad con Windows 7/10/11 (IMPORTANTE)
- **NO convertir** los documentos existentes a formatos de LibreOffice (.odt/.ods/.odp).
  Ya están en .doc/.docx/.xls/.xlsx/.ppt/.pptx/.pps/.xlsb y abren en cualquier Windows.
- Para que lo que Gaby **cree** en rojita siga siendo compatible, configurar LibreOffice:
  *Herramientas → Opciones → Cargar/Guardar → General →*
  "Guardar siempre como":
    - Documentos de texto: **Word 2007-365 (.docx)**
    - Hojas de cálculo: **Excel 2007-365 (.xlsx)**
    - Presentaciones: **PowerPoint 2007-365 (.pptx)**

## Autorecover de Office (`_autorecover/`)
- Los archivos `*.asd` se copiaron renombrados a `*.docx`.
- Abrir cada uno en LibreOffice Writer → revisar → **Guardar como .docx** (no .odt).
- `*.xlsb` y `*.ppt`: abrir y **Guardar como .xlsx / .pptx**.
- Nota: la recuperación de autorecover es "mejor esfuerzo"; algunos pueden no abrir.

## Marcadores
- **Chrome → Firefox**: en Firefox, *Biblioteca (Ctrl+Shift+O) → Importar y respaldar →
  Importar marcadores desde archivo HTML* → elegir `marcadores_chrome.html`.
- **Perfil de Firefox antiguo** (avanzado): en `AppData/Roaming/Mozilla/Firefox/Profiles/`
  hay 3 perfiles. Para restaurar marcadores/contraseñas:
    1. Copiar la carpeta del perfil deseado a `~/.mozilla/firefox/`.
    2. Registrar en `~/.mozilla/firefox/profiles.ini` (o usar el Administrador de perfiles).
  Alternativa simple: importar solo los marcadores desde `places.sqlite` si lo necesitas.

## Contactos
- `contactos.vcf` contiene solo el nombre "GABY" (el .contact original no tenía email/teléfono).

## Chat
- `Chat.txt` se copió a `~/Documentos/`.
EOF
echo "   -> $STAGE/TODO.md"

echo
echo "==============================================================="
echo " Listo. Datos en: $DOCS/RESPALDO-MGCS"
echo " Perfil en      : $STAGE"
echo " Revisa         : $STAGE/TODO.md"
echo "==============================================================="
