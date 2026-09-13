#!/usr/bin/env bash
# sembrar_carta_blanca.sh — alinea las estadísticas de Carta Blanca (FreeCell)
# en Aisleriot (GConf) e inicializa el estado del contador de rachas.
#
# Uso:  ./sembrar_carta_blanca.sh
#
# Requisitos:
#   - aisleriot instalado y ABIERTO AL MENOS UNA VEZ (para que exista la entrada
#     de FreeCell en GConf).
#   - gconftool-2 (paquete gconf2). El script lo instala si falta (repo oficial).
#
# Datos de origen (Acer, Windows 7 "Carta blanca" = FreeCell):
#   2092 jugados / 1769 ganados / 84 % / racha victorias 73 / racha derrotas 11 / racha actual 1
#
# Aisleriot guarda SOLO {wins, total, best, worst} por juego (sin rachas).
# Aquí se siembran wins=1769 y total=2092; las rachas quedan como registro
# histórico y las mantiene el contador (racha_carta_blanca.py).
set -uo pipefail

WON=1769
LOST=323
TOTAL=$((WON + LOST))   # 2092
STREAK_W=73
STREAK_L=11
STREAK_C=1

DOCS="$(xdg-user-dir DOCUMENTS 2>/dev/null)"
[ -z "$DOCS" ] && DOCS="$HOME/Documentos"
mkdir -p "$DOCS"
REPORT="$DOCS/CartaBlanca_stats_historicas.md"
STATE="$HOME/.config/racha_carta_blanca.json"

# gconftool-2 (gconf2). Es seguro: repo oficial Debian/MX, sin telemetría, D-Bus local.
if ! command -v gconftool-2 >/dev/null 2>&1; then
    echo ">> gconftool-2 no presente; instalando gconf2 (repo oficial) ..."
    sudo apt install -y gconf2 || echo "   AVISO: no se pudo instalar gconf2."
fi

# El binario de Aisleriot se llama 'sol' (Debian: /usr/games/sol), no 'aisleriot'.
AISLERIOT_BIN=""
for c in sol aisleriot /usr/games/sol; do
    if command -v "$c" >/dev/null 2>&1; then AISLERIOT_BIN="$c"; break; fi
done

STATUS=""
if [ -z "$AISLERIOT_BIN" ]; then
    echo ">> Aisleriot no instalado (no encuentro 'sol' ni 'aisleriot')."
    echo "   Instálalo y ábrelo una vez: sudo apt install aisleriot"
    STATUS="Aisleriot no instalado."
elif ! command -v gconftool-2 >/dev/null 2>&1; then
    echo ">> gconftool-2 no disponible; no puedo leer/escribir GConf."
    STATUS="gconftool-2 no disponible; no se tocó nada."
else
    echo ">> Aisleriot detectado. Auditando /apps/aisleriot/statistics ..."
    PYOUT="$(python3 - "$WON" "$TOTAL" "$STATE" <<'PY'
import json, os, subprocess, sys
won, total, state = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
KEY = "/apps/aisleriot/statistics"

def get_list():
    try:
        r = subprocess.run(["gconftool-2", "--get", KEY],
                           capture_output=True, text=True, timeout=10)
    except Exception:
        return None
    if r.returncode != 0:
        return None
    s = r.stdout.strip()
    if s.startswith("[") and s.endswith("]"):
        s = s[1:-1]
    if s == "":
        return []
    return [x.strip().strip('"') for x in s.split(",")]

items = get_list()
if items is None:
    print("STATUS=store_no_disponible")
    sys.exit(0)
if not items:
    print("STATUS=sin_entradas (abre Aisleriot una vez para crear la entrada de FreeCell)")
    sys.exit(0)

# Audit: listar entradas (nombre, wins, total, best, worst)
print("AUDIT_ENTRADAS=")
for i in range(0, len(items) - 4, 5):
    print("  %-24s wins=%s total=%s best=%s worst=%s"
          % (items[i], items[i+1], items[i+2], items[i+3], items[i+4]))

idx = None
for i in range(0, len(items) - 4, 5):
    if "freecell" in items[i].lower():
        idx = i
        break
if idx is None:
    print("STATUS=freecell_no_encontrado (entradas: %s)" % ", ".join(items[0::5]))
    sys.exit(0)

old_w, old_t = items[idx+1], items[idx+2]
items[idx+1] = str(won)
items[idx+2] = str(total)
val = "[" + ",".join(items) + "]"
r = subprocess.run(["gconftool-2", "--set", "--type=list", "--list-type=string",
                    KEY, val], capture_output=True, text=True)
if r.returncode != 0:
    print("STATUS=set_fallo (%s)" % r.stderr.strip())
    sys.exit(0)

st = {"record_win": 73, "record_loss": 11, "current_win": 0, "current_loss": 0,
      "last_wins": won, "last_total": total}
os.makedirs(os.path.dirname(state), exist_ok=True)
with open(state, "w") as f:
    json.dump(st, f, indent=2)

print("STATUS=sembrado ok: %s wins=%s->%d total=%s->%d; estado en %s"
      % (items[idx], old_w, won, old_t, total, state))
PY
)"
    echo "$PYOUT"
    STATUS="$(printf '%s\n' "$PYOUT" | grep -m1 '^STATUS=' | sed 's/^STATUS=//')"
    [ -z "$STATUS" ] && STATUS="audit ejecutado (ver salida)."
fi

cat > "$REPORT" <<EOF
# Carta Blanca (FreeCell) — estadísticas históricas

Registro rescatado de la Acer (Windows 7). Valores originales:

| Métrica | Valor |
|---|---|
| Juegos jugados | ${TOTAL} |
| Juegos ganados | ${WON} |
| Porcentaje de victorias | 84 % |
| Racha más larga de victorias | ${STREAK_W} |
| Racha más larga de derrotas | ${STREAK_L} |
| Racha actual | ${STREAK_C} |

## Estado del sembrado en rojita

${STATUS}

## Qué se puede sembrar y qué no

Aisleriot solo almacena **agregados** por juego (\`{wins, total, best, worst}\`);
**no guarda rachas**. Por eso:

| Métrica | Aisleriot (GConf) | Contador propio (JSON) |
|---|---|---|
| Juegos jugados | sí (\`total\`) | — |
| Juegos ganados | sí (\`wins\`) | — |
| Racha victorias | **no** | sí (arranca en ${STREAK_W}) |
| Racha derrotas | **no** | sí (arranca en ${STREAK_L}) |
| Racha actual | **no** | sí (arranca en 0) |

Los records (${STREAK_W} victorias / ${STREAK_L} derrotas) los mantiene
\`~/.config/racha_carta_blanca.json\` y crecen con partidas nuevas.
Datos crudos originales: \`00_METADATA/carta_blanca_stats.md\`, \`.gamestats\` y \`gaby_HKCU.reg\`.

## Contador en el escritorio (Genmon)

\`\`\`bash
sudo apt install xfce4-genmon-plugin
mkdir -p ~/.local/bin
cp racha_carta_blanca.py ~/.local/bin/
\`\`\`
Panel XFCE → clic derecho → Panel → Añadir nuevos elementos → **Monitor genérico**:
- Comando: \`python3 ~/.local/bin/racha_carta_blanca.py\`
- Periodo: **2** segundos
EOF

echo
echo ">> Reporte: $REPORT"
echo ">> $STATUS"
