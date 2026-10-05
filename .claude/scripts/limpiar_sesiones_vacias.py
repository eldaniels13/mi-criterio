#!/usr/bin/env python3
"""Barrido idempotente de sesiones vacías de Claude Code.

Claude Code crea ``~/.claude/projects/<slug>/<session-id>.jsonl`` al arrancar y
no lo borra si la sesión termina sin un prompt real. Esas sesiones se acumulan
y ensucian ``/resume``.

Una sesión está **vacía** si su .jsonl no contiene ninguna línea ``type=user``
ni ``type=assistant`` sin ``isMeta`` (o sea: ningún mensaje real). Las sesiones
con un prompt de usuario pero sin respuesta NO se tocan.

El contenido de una vacía es solo metadato (``mode``, ``permission-mode``,
``system``, ``attachment`` = salida de hooks, ``last-prompt`` sin texto,
``cost-state``) — cero conversación.

Seguridad (por diseño):
  - Dry-run por defecto; solo borra con ``--ejecutar``.
  - ``--backup DIR`` copia .jsonl + carpeta hermana ANTES de borrar
    (borrado reversible; si la copia falla, no borra).
  - Nunca toca la sesión activa (ids leídos de ``~/.claude/sessions/*.json``).
  - Nunca toca .jsonl modificados en los últimos ``--min-edad-min`` minutos.
  - Nunca imprime el contenido de las transcripciones: solo rutas y conteos.
  - Excluye el proyecto del observer de claude-mem (no es del usuario).
  - Borra el .jsonl Y su subcarpeta hermana ``<id>/`` si existe.
  - Idempotente: un archivo ya ausente se ignora.

stdlib, sin red."""

from __future__ import annotations

import argparse
import json
import shutil
import sys
import time
from pathlib import Path

PROJECTS = Path.home() / ".claude" / "projects"
SESSIONS = Path.home() / ".claude" / "sessions"

# Proyectos que NUNCA se tocan: pertenecen a plugins, no al usuario.
# -home-eldaniels--claude-mem-observer-sessions == cwd ~/.claude-mem/observer-sessions
EXCLUIDOS = {"-home-eldaniels--claude-mem-observer-sessions"}

REAL_TYPES = {"user", "assistant"}


def leer_sesiones_activas() -> set[str]:
    """Ids de sesión actualmente abiertas, según ~/.claude/sessions/*.json."""
    activas: set[str] = set()
    if not SESSIONS.is_dir():
        return activas
    for p in SESSIONS.glob("*.json"):
        try:
            datos = json.loads(p.read_text(encoding="utf-8"))
        except (OSError, ValueError):
            continue
        sid = datos.get("sessionId") if isinstance(datos, dict) else None
        if sid:
            activas.add(str(sid))
    return activas


def analizar(path: Path) -> tuple[dict[str, int], int]:
    """Devuelve (conteo por ``type``, nº de mensajes reales) de un .jsonl.

    Una línea ilegible cuenta como mensaje real (conservador: no borra)."""
    conteo: dict[str, int] = {}
    reales = 0
    with path.open("r", encoding="utf-8", errors="replace") as f:
        for linea in f:
            linea = linea.strip()
            if not linea:
                continue
            try:
                obj = json.loads(linea)
            except ValueError:
                return conteo, reales + 1
            if not isinstance(obj, dict):
                continue
            t = str(obj.get("type", "?"))
            conteo[t] = conteo.get(t, 0) + 1
            if t in REAL_TYPES and not obj.get("isMeta"):
                reales += 1
    return conteo, reales


def resumen_tipos(conteo: dict[str, int]) -> str:
    return " ".join(f"{t}×{n}" for t, n in sorted(conteo.items()))


def fmt_bytes(n: int) -> str:
    if n >= 1024 * 1024:
        return f"{n / (1024 * 1024):.1f} MB"
    if n >= 1024:
        return f"{n / 1024:.0f} KB"
    return f"{n} B"


def parsear() -> argparse.Namespace:
    ap = argparse.ArgumentParser(
        description="Borra sesiones vacías de Claude Code (dry-run por defecto).",
    )
    ap.add_argument(
        "--ejecutar",
        action="store_true",
        help="borra de verdad (sin este flag solo se reporta)",
    )
    ap.add_argument(
        "--backup",
        metavar="DIR",
        help="copia .jsonl + carpeta hermana a DIR/<fecha>/ antes de borrar (reversible)",
    )
    ap.add_argument(
        "--min-edad-min",
        type=int,
        default=15,
        metavar="N",
        help="ignora .jsonl modificados en los últimos N minutos (default 15)",
    )
    ap.add_argument(
        "--min-age-dias",
        type=float,
        default=0,
        metavar="N",
        help="solo considera sesiones de más de N días (default 0 = sin filtro)",
    )
    ap.add_argument(
        "--incluir-observer",
        action="store_true",
        help="incluye también el proyecto del observer de claude-mem (no recomendado)",
    )
    ap.add_argument(
        "--silencioso",
        action="store_true",
        help="salida mínima y exit 0 siempre (para uso no interactivo)",
    )
    return ap.parse_args()


def main() -> int:
    args = parsear()
    activas = leer_sesiones_activas()
    ahora = time.time()
    corte_reciente = ahora - args.min_edad_min * 60
    corte_viejo = ahora - args.min_age_dias * 86400

    excluidos = set(EXCLUIDOS)
    if args.incluir_observer:
        excluidos = set()

    candidatos: list[tuple[Path, Path | None, int, str]] = []
    n_activas = n_recientes = 0

    if not PROJECTS.is_dir():
        if not args.silencioso:
            print(f"No existe {PROJECTS}", file=sys.stderr)
        return 0

    for proj in sorted(PROJECTS.iterdir()):
        if not proj.is_dir() or proj.name in excluidos:
            continue
        for jl in sorted(proj.glob("*.jsonl")):
            sid = jl.stem
            try:
                st = jl.stat()
            except OSError:
                continue
            if sid in activas:
                n_activas += 1
                continue
            if st.st_mtime > corte_reciente:
                n_recientes += 1
                continue
            if st.st_mtime > corte_viejo:
                continue
            try:
                conteo, reales = analizar(jl)
            except OSError:
                continue
            if reales > 0:
                continue
            hermana = jl.with_suffix("")
            candidatos.append(
                (jl, hermana if hermana.is_dir() else None, st.st_size, resumen_tipos(conteo))
            )

    total_bytes = sum(b for _, _, b, _ in candidatos)

    if not args.silencioso:
        if not candidatos:
            print("No hay sesiones vacías que limpiar.")
        else:
            modo = "BORRANDO" if args.ejecutar else "[dry-run] borraría"
            print(
                f"Sesiones vacías: {len(candidatos)} ({fmt_bytes(total_bytes)})"
                f"  modo: {modo}"
            )
            ultimo_proj = None
            for jl, hermana, b, resumen in candidatos:
                if jl.parent != ultimo_proj:
                    ultimo_proj = jl.parent
                    print(f"\n  {jl.parent.name}/")
                sufijo = " (+carpeta hermana)" if hermana else ""
                print(f"    {jl.name}  {fmt_bytes(b)}  0 mensajes · {resumen}{sufijo}")
        print(
            f"\nExcluidas: {n_activas} activas · {n_recientes} recientes "
            f"(<{args.min_edad_min} min)"
        )
        if not args.ejecutar and candidatos:
            print("Reejecuta con --ejecutar para borrar (recomendado: + --backup DIR).")

    if args.ejecutar:
        # Releer activas justo antes de borrar: ventana mínima de carrera.
        activas = leer_sesiones_activas()
        destino = None
        if args.backup:
            destino = Path(args.backup).expanduser() / time.strftime("%Y-%m-%d_%H%M%S")
            try:
                destino.mkdir(parents=True, exist_ok=True)
            except OSError as exc:
                print(f"error: no pude crear el respaldo en {destino}: {exc}", file=sys.stderr)
                return 0
        borrados = carpetas = liberados = fallos = 0
        for jl, hermana, b, _ in candidatos:
            if jl.stem in activas:
                continue
            if destino is not None:
                try:
                    dst = destino / jl.parent.name
                    dst.mkdir(parents=True, exist_ok=True)
                    shutil.copy2(jl, dst / jl.name)
                    if hermana is not None:
                        shutil.copytree(hermana, dst / hermana.name)
                except OSError:
                    fallos += 1
                    continue
            try:
                jl.unlink()
                borrados += 1
                liberados += b
            except FileNotFoundError:
                continue
            except OSError:
                continue
            if hermana is not None:
                try:
                    shutil.rmtree(hermana)
                    carpetas += 1
                except OSError:
                    pass
        if not args.silencioso:
            print(
                f"\nHecho: {borrados} .jsonl y {carpetas} carpetas borradas "
                f"({fmt_bytes(liberados)})."
            )
            if destino is not None:
                print(f"Respaldo reversible en: {destino}")
            if fallos:
                print(f"Fallos de respaldo (no borrados): {fallos}")

    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except KeyboardInterrupt:
        sys.exit(130)
    except Exception as exc:  # nunca romper al invocador
        print(f"error: {exc}", file=sys.stderr)
        sys.exit(0)
