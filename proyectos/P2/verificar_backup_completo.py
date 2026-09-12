#!/usr/bin/env python3
# ─────────────────────────────────────────────────────────────────────────
#  verificar_backup_completo.py — gate de borrado: ¿es seguro eliminar el
#  ORIGEN sin perder nada que importe?
#
#  PROBLEMA QUE RESUELVE
#  Un backup reorganizado (carpetas temáticas + cuarentena de dedup) no se
#  puede comparar por rutas con un `rsync` simple: los duplicados movidos a
#  cuarentena harían saltar falsos "faltantes". Este script compara el ORIGEN
#  contra la UNIÓN (árbol principal + cuarentena) y responde con un código de
#  salida si es seguro borrar el origen.
#
#  QUÉ HACE
#  Fase 1 (en el dispositivo origen): inventario ruta+tamaño (+sha256 opcional)
#  Fase 2 (donde vive el backup):      verifica origen ⊆ backup
#
#  Reglas (no negociables, ver P2 runbook §0):
#   · se compara por RUTA + TAMAÑO; nunca por nombre suelto
#   · la basura de sistema (Thumbs.db, desktop.ini, ...) se ignora: fue podada
#   · un archivo en cuarentena cuenta como PRESENTE (contenido idéntico)
#   · --hash añade verificación de contenido (lento: lee todo el origen)
#   · --nombre acepta como "reubicado" un archivo con MISMO nombre+tamaño en
#     otra ruta (reorganizaciones documentadas); se reporta aparte, no como
#     coincidencia exacta — no es prueba de contenido
#
#  USO
#    # todo local (origen y backup en la misma máquina)
#    ./verificar_backup_completo.py todo  FUENTE  RAIZ_BACKUP
#
#    # origen remoto (p. ej. Acer live) → backup en otra máquina
#    #   en el origen:
#    ./verificar_backup_completo.py inventario FUENTE > origen.tsv
#    #   donde está el backup:
#    ./verificar_backup_completo.py verificar RAIZ_BACKUP origen.tsv
#
#  SALIDA: 0 = seguro borrar el origen · 1 = hay faltantes · 2 = error de uso
# ─────────────────────────────────────────────────────────────────────────
import os
import sys
import fnmatch
import hashlib
from collections import defaultdict

# Patrones de basura de sistema podada (espejo de exclusiones_poda.txt).
JUNK_DEFECTO = [
    "desktop.ini", "Thumbs.db", "ehthumbs.db", "ehthumbs_vista.db",
    ".DS_Store", "~$*", "*.tmp", "*.TMP",
]
JUNK_DIRS = ["$RECYCLE.BIN", "System Volume Information"]

SUB_CARPETA = "RESPALDO-MGCS"          # nombre del árbol respaldado
CUARENTENA = os.path.join("00_METADATA", "duplicados")


def es_basura(rel, patrones):
    partes = rel.split(os.sep)
    if any(p in JUNK_DIRS for p in partes):
        return True
    nombre = partes[-1]
    return any(fnmatch.fnmatch(nombre.lower(), p.lower()) for p in patrones)


def leer_patrones(raiz_backup):
    f = os.path.join(raiz_backup, "00_METADATA", "exclusiones_poda.txt")
    if not os.path.isfile(f):
        return JUNK_DEFECTO
    pats = []
    with open(f, encoding="utf-8", errors="replace") as fh:
        for ln in fh:
            ln = ln.strip()
            if ln and not ln.startswith("#") and not ln.endswith("/"):
                pats.append(ln)
    return pats or JUNK_DEFECTO


def sha256(path, bloque=1 << 20):
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(bloque), b""):
            h.update(chunk)
    return h.hexdigest()


# ── FASE 1: inventario del origen ────────────────────────────────────────
def inventario(fuente, con_hash):
    if not os.path.isdir(fuente):
        print(f"ERROR: la fuente no es un directorio: {fuente}", file=sys.stderr)
        return 2
    patrones = JUNK_DEFECTO
    total = basura = 0
    for dp, dn, fn in os.walk(fuente):
        dn[:] = [d for d in dn if d not in JUNK_DIRS]
        for f in fn:
            rel = os.path.relpath(os.path.join(dp, f), fuente)
            total += 1
            if es_basura(rel, patrones):
                basura += 1
                continue
            full = os.path.join(dp, f)
            try:
                sz = os.path.getsize(full)
            except OSError:
                continue
            if con_hash:
                try:
                    print(f"{rel}\t{sz}\t{sha256(full)}")
                except OSError:
                    continue
            else:
                print(f"{rel}\t{sz}")
    print(f"[inventario] {total - basura} archivos · {basura} basura podada (ignorada)",
          file=sys.stderr)
    return 0


# ── FASE 2: verificación origen ⊆ backup ─────────────────────────────────
def raices_backup(raiz):
    """Devuelve las raíces cuyo relpath es relativo a RESPALDO-MGCS."""
    r = [os.path.join(raiz, SUB_CARPETA)]
    c = os.path.join(raiz, CUARENTENA, SUB_CARPETA)
    if os.path.isdir(c):
        r.append(c)
    return [x for x in r if os.path.isdir(x)]


def indice_backup(raices):
    """relpath -> tamaño; y tamaño -> [fullpaths] para hashing perezoso."""
    idx, por_tam = {}, defaultdict(list)
    for raiz in raices:
        for dp, dn, fn in os.walk(raiz):
            for f in fn:
                full = os.path.join(dp, f)
                rel = os.path.relpath(full, raiz)
                try:
                    sz = os.path.getsize(full)
                except OSError:
                    continue
                idx.setdefault(rel, sz)
                por_tam[sz].append(full)
    return idx, por_tam


def verificar(raiz_backup, inv_path, con_hash, por_nombre=False):
    raices = raices_backup(raiz_backup)
    if not raices:
        print(f"ERROR: no encuentro '{SUB_CARPETA}' ni "
              f"'{os.path.join(CUARENTENA, SUB_CARPETA)}' dentro de {raiz_backup}",
              file=sys.stderr)
        return 2
    print(f"[verificar] backup: {raiz_backup}")
    for r in raices:
        print(f"            + {os.path.relpath(r, raiz_backup)}")
    idx, por_tam = indice_backup(raices)
    patrones = leer_patrones(raiz_backup)
    print(f"[verificar] índice del backup: {len(idx)} archivos")

    # Hash perezoso: sólo se calcula para anomalías de ruta/tamaño (nunca
    # sobre todo el backup), y se cachea por ruta.
    cache_hash = {}

    def buscar_por_hash(h, sz):
        for full in por_tam.get(sz, []):
            if full not in cache_hash:
                try:
                    cache_hash[full] = sha256(full)
                except OSError:
                    cache_hash[full] = None
            if cache_hash[full] == h:
                return True
        return False

    # Índice basename -> [(tamaño, relpath)] para el modo --nombre, que acepta
    # como "reubicado" un archivo movido de carpeta (misma ruta de nombre y
    # mismo tamaño). NO es prueba de contenido: se reporta aparte, nunca como
    # coincidencia exacta.
    por_nombre_idx = None
    if por_nombre:
        por_nombre_idx = defaultdict(list)
        for r_, s_ in idx.items():
            por_nombre_idx[os.path.basename(r_)].append((s_, r_))

    ok = faltante = distinto = reubicado = basura = 0
    faltantes, distintos, reubicados = [], [], []
    # utf-8-sig absorbe el BOM de los manifiestos generados en Windows;
    # se normaliza \ → / para que las rutas casen con el índice Linux.
    with open(inv_path, encoding="utf-8-sig", errors="replace") as fh:
        for ln in fh:
            ln = ln.rstrip("\r\n")
            if not ln:
                continue
            campos = ln.split("\t")
            rel, sz = campos[0].replace("\\", "/"), int(campos[1])
            h = campos[2] if len(campos) > 2 else None
            if es_basura(rel, patrones):
                basura += 1
                continue
            if rel in idx and idx[rel] == sz:
                ok += 1
            elif rel in idx:
                distinto += 1
                distintos.append((rel, sz, idx[rel]))
            elif con_hash and h and buscar_por_hash(h, sz):
                # contenido idéntico en otra ruta (típico tras reorganización)
                ok += 1
                reubicado += 1
            elif por_nombre_idx is not None:
                cand = [p for s, p in por_nombre_idx.get(os.path.basename(rel), [])
                        if s == sz]
                if cand:
                    ok += 1
                    reubicado += 1
                    reubicados.append((rel, sz, cand[0]))
                else:
                    faltante += 1
                    faltantes.append((rel, sz))
            else:
                faltante += 1
                faltantes.append((rel, sz))

    total = ok + faltante + distinto
    print()
    print(f"  origen vs backup: {total} archivos"
          + (f" · {basura} basura ignorada" if basura else ""))
    print(f"  ✅ presentes : {ok}" + (f"  (de ellos {reubicado} hallados en otra ruta)"
                                    if reubicado else ""))
    print(f"  🔴 faltantes : {faltante}")
    print(f"  🟠 distintos : {distinto}")

    if reubicados:
        print("\n  ↪  REUBICADOS (mismo nombre+tamaño en otra ruta — reorganización):")
        for rel, sz, dest in reubicados[:50]:
            print(f"     {sz:>12}  {rel}  ->  {dest}")
        if len(reubicados) > 50:
            print(f"     ... y {len(reubicados) - 50} más")
    if faltantes:
        print("\n  🔴 FALTANTES (en el origen, no en el backup):")
        for rel, sz in faltantes[:50]:
            print(f"     {sz:>12}  {rel}")
        if len(faltantes) > 50:
            print(f"     ... y {len(faltantes) - 50} más")
    if distintos:
        print("\n  🟠 TAMAÑO/CONTENIDO DISTINTO:")
        for rel, a, b in distintos[:50]:
            print(f"     origen={a} backup={b}  {rel}")
        if len(distintos) > 50:
            print(f"     ... y {len(distintos) - 50} más")

    print()
    if faltante == 0 and distinto == 0:
        print("  ✅ SEGURO BORRAR EL ORIGEN — todo el contenido está en el backup.")
        return 0
    print("  🔴 NO BORRAR EL ORIGEN — hay contenido sin respaldar.")
    return 1


# ── CLI ──────────────────────────────────────────────────────────────────
def uso():
    print(__doc__ or "")
    print("uso: verificar_backup_completo.py {inventario|verificar|todo} ...")
    return 2


def main(argv):
    con_hash = "--hash" in argv
    por_nombre = "--nombre" in argv
    argv = [a for a in argv if a not in ("--hash", "--nombre")]
    if len(argv) < 2:
        return uso()
    modo = argv[0]
    if modo == "inventario" and len(argv) >= 2:
        return inventario(argv[1], con_hash)
    if modo == "verificar" and len(argv) >= 3:
        return verificar(argv[1], argv[2], con_hash, por_nombre)
    if modo == "todo" and len(argv) >= 3:
        fuente, raiz = argv[1], argv[2]
        tmp = "/tmp/_inv_backup.tsv"
        rc = inventario(fuente, con_hash)
        if rc:
            return rc
        # re-ejecuta capturando a archivo
        import subprocess
        with open(tmp, "w", encoding="utf-8") as fh:
            rc = subprocess.call([sys.executable, __file__,
                                  "inventario", fuente] + (["--hash"] if con_hash else []),
                                 stdout=fh)
        if rc:
            return rc
        return verificar(raiz, tmp, con_hash, por_nombre)
    return uso()


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
