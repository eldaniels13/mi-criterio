#!/usr/bin/env python3
"""Genera los adaptadores de contexto por herramienta y verifica presupuesto."""
import argparse
import datetime as dt
import hashlib
import json
import os
import re
import sys
from pathlib import Path

HOME = Path.home()
MI = HOME / "Codes/mi-criterio"
PROFILE = HOME / ".agents/perfil_maestro_privado.md"
GLOBAL = MI / "AGENTS.global.md"
REPO = MI / "AGENTS.md"
ROOT_CLAUDE = MI / "CLAUDE.md"
CLAUDE_GLOBAL = HOME / ".claude/CLAUDE.md"
OPENCODE_GLOBAL = HOME / ".config/opencode/AGENTS.md"
MANIFEST = HOME / ".agents/contexto_manifest.json"
AUTO_MEMORY = HOME / ".claude/projects/-home-eldaniels-Codes-mi-criterio/memory/MEMORY.md"
HERMES = HOME / ".hermes"
CLAUDE_MEM_RESERVE = 4096
BUDGETS = {"claude": 11000, "opencode": 8000, "hermes": 4000}


def sha(b):
    return hashlib.sha256(b).hexdigest()


def text(p):
    return p.read_text(encoding="utf-8")


def data(p):
    return p.read_bytes()


def falla(msg):
    print(f"FALLA: {msg}", file=sys.stderr)
    raise SystemExit(1)


def item(role, path, payload=None, reserve=0):
    b = payload if payload is not None else (data(path) if path and path.exists() else b"")
    return {
        "role": role,
        "path": str(path) if path else None,
        "bytes": len(b) if b else reserve,
        "sha256": sha(b) if b else None,
    }


def flat_text(title, profile_b, global_b, extra=""):
    return (
        f"# {title} (generado)\n"
        "> Generado por .claude/scripts/generar_contexto.py; NO EDITAR.\n"
        f"> Fuentes: perfil sha256={sha(profile_b)}; global sha256={sha(global_b)}\n\n"
        "## Perfil maestro privado V1\n\n"
        + profile_b.decode("utf-8")
        + "\n\n## Reglas globales\n\n"
        + global_b.decode("utf-8")
        + extra
    )


def claude_text(profile_b, global_b):
    return flat_text(
        "Claude Code · contexto global",
        profile_b,
        global_b,
        "\n\n# graphify\n"
        "- **graphify** (`~/.claude/skills/graphify/SKILL.md`) - any input to knowledge graph. Trigger: `/graphify`\n"
        "When the user types `/graphify`, invoke the Skill tool with `skill: \"graphify\"` before doing anything else.\n",
    )


def opencode_text(profile_b, global_b):
    return flat_text("OpenCode · contexto global", profile_b, global_b)


def auto_memory():
    if not AUTO_MEMORY.exists():
        return b""
    lines = text(AUTO_MEMORY).splitlines()[:200]
    return ("\n".join(lines)).encode("utf-8")[:25000]


def hermes_limits():
    cfg = text(HERMES / "config.yaml")
    u = re.search(r"^\s*user_char_limit:\s*(\d+)", cfg, re.M)
    m = re.search(r"^\s*memory_char_limit:\s*(\d+)", cfg, re.M)
    return int(u.group(1)) if u else 1375, int(m.group(1)) if m else 2200


def hermes_context():
    for name in (".hermes.md", "AGENTS.override.md", "AGENTS.md"):
        p = MI / name
        if p.exists():
            return p
    return None


def load_sets(profile_b, global_b, claude_b, opencode_b):
    c = [
        item("global", CLAUDE_GLOBAL, claude_b),
        item("root_claude", ROOT_CLAUDE),
        item("repo_agents", REPO),
    ]
    mem = auto_memory()
    if mem:
        c.append(item("auto_memory", AUTO_MEMORY, mem))
    rules = MI / ".claude/rules"
    if rules.exists():
        for p in sorted(rules.glob("*.md")):
            c.append(item("rule", p))
    local = MI / "CLAUDE.local.md"
    if local.exists():
        c.append(item("local", local))
    c.append(item("claude_mem_reserve", None, b"", reserve=CLAUDE_MEM_RESERVE))

    o = [
        item("global", OPENCODE_GLOBAL, opencode_b),
        item("repo_agents", REPO),
    ]

    hctx = hermes_context()
    h = [
        item("soul", HERMES / "SOUL.md"),
        item("user", HERMES / "memories/USER.md"),
        item("memory", HERMES / "memories/MEMORY.md"),
        item("project_context", hctx),
    ]
    return {"claude": c, "opencode": o, "hermes": h}


def duplicates(loads):
    out = {}
    for tool, items in loads.items():
        seen = {}
        dup = []
        for it in items:
            h = it["sha256"]
            if not h:
                continue
            if h in seen:
                dup.append({"sha256": h, "roles": [seen[h], it["role"]]})
            else:
                seen[h] = it["role"]
        if dup:
            out[tool] = dup
    return out


def totals(loads):
    out = {}
    for tool, items in loads.items():
        b = sum(i["bytes"] for i in items)
        out[tool] = {"bytes": b, "tokens_est": round(b / 4)}
    return out


def manifest(profile_b, global_b, claude_b, opencode_b, loads, tot, dups):
    return {
        "generated_at": dt.datetime.now(dt.timezone.utc).isoformat(),
        "sources": {
            "profile": {"path": str(PROFILE), **item("profile", PROFILE, profile_b)},
            "global": {"path": str(GLOBAL), **item("global", GLOBAL, global_b)},
            "repo": {"path": str(REPO), **item("repo", REPO)},
        },
        "artifacts": {
            "claude_global": {"path": str(CLAUDE_GLOBAL), "bytes": len(claude_b), "sha256": sha(claude_b)},
            "opencode_global": {"path": str(OPENCODE_GLOBAL), "bytes": len(opencode_b), "sha256": sha(opencode_b)},
        },
        "load_sets": loads,
        "totals": tot,
        "budgets": BUDGETS,
        "duplicates": dups,
        "hermes": {
            "generated": False,
            "global_ops_loaded": False,
            "note": "Hermes usa SOUL.md + memories; no se sobrescribe para no romper su ciclo nativo.",
        },
        "claude_mem": {"measured": False, "reserve_bytes": CLAUDE_MEM_RESERVE},
    }


def write(path, b):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(b)
    os.chmod(path, 0o600)


def check(profile_b, global_b, claude_b, opencode_b):
    problems = []
    for p, expected, name in ((CLAUDE_GLOBAL, claude_b, "Claude global"), (OPENCODE_GLOBAL, opencode_b, "OpenCode global")):
        if not p.exists():
            problems.append(f"{name}: falta {p}")
        elif data(p) != expected:
            problems.append(f"{name}: desactualizado; corre --write")
    if not MANIFEST.exists():
        problems.append(f"manifiesto: falta {MANIFEST}")
    else:
        try:
            m = json.loads(text(MANIFEST))
            if m.get("sources", {}).get("profile", {}).get("sha256") != sha(profile_b):
                problems.append("manifiesto: hash del perfil desactualizado")
            if m.get("sources", {}).get("global", {}).get("sha256") != sha(global_b):
                problems.append("manifiesto: hash de AGENTS.global desactualizado")
            if m.get("sources", {}).get("repo", {}).get("sha256") != sha(data(REPO)):
                problems.append("manifiesto: hash de AGENTS.md desactualizado")
        except json.JSONDecodeError:
            problems.append("manifiesto: JSON inválido")
    return problems


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--check", action="store_true", help="verifica sin escribir")
    a = ap.parse_args()

    for p in (PROFILE, GLOBAL, REPO, ROOT_CLAUDE):
        if not p.exists():
            falla(f"fuente faltante: {p}")

    profile_b, global_b = data(PROFILE), data(GLOBAL)
    claude_b = claude_text(profile_b, global_b).encode("utf-8")
    opencode_b = opencode_text(profile_b, global_b).encode("utf-8")

    if a.check:
        problems = check(profile_b, global_b, claude_b, opencode_b)
        if problems:
            for p in problems:
                print(f"PENDIENTE: {p}", file=sys.stderr)
            raise SystemExit(1)
    else:
        write(CLAUDE_GLOBAL, claude_b)
        write(OPENCODE_GLOBAL, opencode_b)

    loads = load_sets(profile_b, global_b, claude_b, opencode_b)
    tot = totals(loads)
    dups = duplicates(loads)
    hu, hm = hermes_limits()
    user_chars = len(text(HERMES / "memories/USER.md")) if (HERMES / "memories/USER.md").exists() else 0
    memory_chars = len(text(HERMES / "memories/MEMORY.md")) if (HERMES / "memories/MEMORY.md").exists() else 0

    m = manifest(profile_b, global_b, claude_b, opencode_b, loads, tot, dups)
    m["hermes"].update({"user_chars": user_chars, "user_limit": hu, "memory_chars": memory_chars, "memory_limit": hm})
    if not a.check:
        write(MANIFEST, (json.dumps(m, ensure_ascii=False, indent=1, sort_keys=True) + "\n").encode("utf-8"))

    print("Contexto por herramienta:")
    for tool in ("claude", "opencode", "hermes"):
        t = tot[tool]
        print(f"  {tool:8s} {t['bytes']:7d} bytes ~ {t['tokens_est']:5d} tok  budget {BUDGETS[tool]}")

    print(f"  Hermes USER {user_chars}/{hu} chars · MEMORY {memory_chars}/{hm} chars")
    print("  Hermes global_ops_loaded: no (nativo; no se sobrescribe)")

    bad = False
    for tool, t in tot.items():
        if t["tokens_est"] > BUDGETS[tool]:
            print(f"PRESUPUESTO: {tool} {t['tokens_est']} > {BUDGETS[tool]}", file=sys.stderr)
            bad = True
    if dups:
        print(f"DUPLICADOS: {json.dumps(dups, ensure_ascii=False)}", file=sys.stderr)
        bad = True
    if user_chars > hu or memory_chars > hm:
        print("HERMES: memoria fuera de límite", file=sys.stderr)
        bad = True
    if bad:
        raise SystemExit(1)
    if a.check:
        print("Contexto global: OK")


if __name__ == "__main__":
    main()
