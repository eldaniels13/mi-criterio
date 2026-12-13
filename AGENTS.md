# AGENTS.md

Canonical repository instructions for all agents in `mi-criterio`. Global rules live in
`AGENTS.global.md` and are loaded per tool by the generated adapters. `CLAUDE.md` is a mirror
plus Claude Code specifics. If this file and other docs disagree, trust this file + git log +
the disk over prose.

## What this repo is

A personal knowledge architecture, not a software project. No code, build, test, lint, or CI.
Work here = editing structured docs and git hygiene. Docs are authored in Spanish; preserve
existing style and language. "El historial de Git es el historial de pensamiento" — eldaniels
owns and controls the repo; suggest commits for meaningful updates, don't bulk-commit.

## Contexto multi-agente

- Fuentes: `~/.agents/perfil_maestro_privado.md` (privado), `AGENTS.global.md` (global) y
  `AGENTS.md` (repo).
- Adaptadores: `~/.claude/CLAUDE.md` y `~/.config/opencode/AGENTS.md` (planos generados;
  ninguno depende de `@`).
- Hermes usa `SOUL.md` + `memories/USER.md` + `memories/MEMORY.md` nativos; no se sobrescribe
  para no romper su ciclo de aprendizaje. Su integración con `AGENTS.global.md` se decide en P5.
- Generar/verificar: `python3 .claude/scripts/generar_contexto.py` y `--check`.
- No editar adaptadores a mano; editar fuentes y regenerar.
- Presupuesto: Claude 11k, OpenCode 8k, Hermes 4k tokens; el generador falla si se excede,
  duplica o deja artefactos viejos.

## Layout (3 layers)

1. `inbox/` — unclassified capture. Names: `DD-MM-YY_{handoff|captura}_tema-kebab.md`
   (templates in `inbox/_PLANTILLAS/`; files starting `_` are never processed).
2. `proyectos/P1–P8/` — canonical, per-lens criterion. One canonical doc per subproject,
   updated in place, **no dates in filenames**. `proyectos/P#/P#_*.txt` lenses are context
   to paste into conversations, not code.
3. Distilled, top-level: `perfil_maestro_eldaniels_v2.txt` (V2 pública; se redacta después del
   Batch 2), `proyectos_instrucciones_eldaniels_v2.txt`,
   `activacion_cruzada_eldaniels_final.txt`, `ToDo_global_eldaniels.md` (states: `[x]` done,
   `[~]` in progress, `[ ]` pending).

`_index.md` is a navigable map of the above, but **the disk is the source of truth**, not the
index. Update it whenever files move/are added.

`AGENTS.global.md` es la fuente canónica de las reglas globales. `AGENTS.md` no las repite.

## Roles de documentos

| Archivo | Uso |
|---|---|
| `perfil_maestro_eldaniels_v2.txt` | V2 pública, pendiente de redactar después del Batch 2. No editar a ciegas. |
| `~/.agents/perfil_maestro_privado.md` | V1 privada, completa y local. No va al repo público. |
| `proyectos_instrucciones_eldaniels_v2.txt` | Cómo usar los lentes P1–P8 juntos. |
| `proyectos/P*/` | Lente individual para pegar cuando se trabaja un dominio. |
| `activacion_cruzada_eldaniels_final.txt` | Sintaxis de activación cruzada. |
| `ToDo_global_eldaniels.md` | Lista maestra: `[x]` hecho, `[~]` en curso, `[ ]` pendiente. |
| `P8_Backup_Wiki/` | Estrategia de backup e inventario de archivos críticos. |
| `recursos/` | Guías de referencia guardadas. |
| `inbox/` | Captura, handoffs y sesiones; `sesiones/` ya no existe. |

## Batch 2 (en curso — gate por conversación)

- Prompt canónico: `inbox/12-10-26_captura_prompt-analisis-batch2-evolucion.md`.
- **Gate por conversación (fail-closed, 22-11-26):** una conversación es parseable si
  dominio = personal + sin candidatos pendientes + estructura válida. Ya **no** se exige
  `pendientes == 0` global; las conversaciones con candidatos van a cuarentena.
  Estado y plan de parseo (tandas + subagentes): ToDo sección
  "BATCH 2 Y CONSOLIDACIÓN DE CONOCIMIENTO IA".
- Respetar las paradas P1–P5 del prompt; no crear arquitectura nueva (`_index`, `profile/`,
  `methodology/`, `patterns/`, `timeline/`, `open-questions.md`, cambios en `P#` o `ToDo`)
  hasta terminar de parsear el batch.
- Evidencia `conv_id#turno`; separar modelo de usuario; sin diagnósticos clínicos.

## Interconexiones de lentes

- Finanzas ↔ Geopolítica ↔ Energía (coevolucionan).
- Programación ↔ Finanzas (Excel compartido).
- CNC ↔ Ingeniería (física aplicada, materiales).
- Energía ↔ Filosofía (Solarpunk).
- Ayuda Futuro ↔ todos (decisiones de carrera con varios lentes).

## Core workflows

- **Ingesting a handoff/captura** → follow `.claude/commands/process-inbox.md` step by step.
  Invariants: reconcile disk vs `_index.md` first (orphans/ghosts via the `awk`+`comm`
  snippets there); prefer `FUSIONAR` (append) into the existing canonical doc over new files;
  ask before creating new folders or on ambiguous classification; propose commits, never run
  them; nothing in the repo is ever deleted (`DESCARTAR` must be justified).
- **Lossless distillation is machine-checked, not eyeballed**:
  `.claude/scripts/verificar_residuo.sh FUENTE DESTINO` (or `--lote DESTINO SRC...`).
  A file is only marked `archivado` when 🔴 `perdida == 0` (script exits 1 otherwise).
  Data-hard tokens (commands, paths, versions, hashes, measures) survive verbatim.
- **Writing a handoff** → `.claude/commands/handoff.md` + `inbox/_PLANTILLAS/handoff.md`.
  Verify every file path before writing it (past handoffs cited files that never existed or
  lived elsewhere). "Diseñado" ≠ "medido": never report something working that wasn't run.
  State honestly: half-done = 🟡, not ✅.

## Session steering (trigger phrases)

When eldaniels opens a session with "retomar", "hagamos pendientes", "qué urge?",
"qué hacemos hoy?", "qué procede?", "what should we tackle next" (or equivalents), read
`ToDo_global_eldaniels.md` and proactively suggest the most urgent pending items — including
projects like YazSaraí landing page, now a **personal learning project** (client discontinued 13-12-26; tracker: `recursos/yazsarai_landing_page.md`,
guide: `proyectos/P2/deployment_landing_pages.md`).

## Git conventions (repo)

- Regla global: el agente solo corre git de lectura (`status`, `diff`, `log`); ver
  `AGENTS.global.md`.
- Work on `feature/N-*` branches; feature branches get merged into local `main`. `origin/main`
  (public, `git@github.com:eldaniels13/mi-criterio.git`) is pushed deliberately and currently
  lags local `main` by dozens of commits — do not assume local == remote.
- Commit style follows git log (not the older `update P3:` prose): lowercase conventional
  commits with a `P#`/resources scope, e.g. `docs(P2): ...`, `feat(P6): ...`,
  `inbox(add): DD-MM-YY_tema`, `refactor(P8): ...`, `chore: ...`.
- Pre-push gate: `.claude/scripts/auditar_pre_push.sh` (diffs vs `origin/main`; `--tree` scans
  everything). Exits: 0 clean, 1 decide, 2 hard credential block. It never prints matched
  content — only location + category; open the line yourself to decide.

## Privacy / sensitivity (this is a PUBLIC repo)

- Never commit or push credentials or real financial data. Real finances live in a separate
  private repo, not here. `.gitignore` blocks the known set: Tuya `local_key`/`devices.json`,
  `*_privado.txt`, `*_sensible.*`, `*.key`, `.webui_secret_key`, CV drafts. Anonymize as
  `[redactado]` / `Cuenta-1..N` / `~`.
- Do not push these gitignored local dirs either: `graphify-out/` (mirrors all repo content
  incl. personal data), `.agents/`, `.claude/skills/`, `.hermes/`, `skills/` (raíz),
  `skills-lock.json`, `.claude/settings.local.json`. Skills cross-AI: ver
  `recursos/skills_setup_reference.md`.
- Privacidad general y perfil privado: ver `AGENTS.global.md`.

## Graphify subproject (knowledge graph)

- `graphify-out/` is the graph pipeline output (graph.json, GRAPH_REPORT.md, graph.html,
  manifest.json, cost.json). Never publish it.
- Identity policy: `eldaniels = daniel garcia` (one professional identity). In the graph the
  equivalence is structural: `perfil_maestro_eldaniels_identity` —same_as→ CV hub —same_as→
  `perfil_profesional_linkedin` (source_url = public LinkedIn). GitHub profile and repo are
  linked via `conceptually_related_to`.
- PII rule: never embed PII in node labels — when PII must be referenced, use the public
  professional links: LinkedIn `https://www.linkedin.com/in/josé-daniel-garcía-castro-ba44b4314`,
  GitHub `https://github.com/eldaniels13`, repo `https://github.com/eldaniels13/mi-criterio`.
  Labels use `[redactado]` / `[perfil profesional]` / `[universidad]` / `[ciudad]` placeholders.
- After every `/graphify` extraction-merge (full run or `--update`), run
  `.claude/scripts/graphify_clean.py` BEFORE building the graph. It is deterministic and
  idempotent: redacts PII, normalizes paths, adds the identity link edges (EXTRACTED, source
  README.md).
- Extraction subagent instructions must include the PII policy block (strict redaction, public
  source_url, eldaniels↔daniel garcia mapping).

## Gotchas

- `README.md` still references `sesiones/` y `cronograma_intereses.md` — ninguno existe en disco
  (`sesiones/` se renombró a `inbox/`; el timeline nunca se creó). Se actualiza al cierre.
- `CLAUDE.md` es espejo de este archivo; `.claude/CLAUDE.md` se consolidó en el root.
- `perfil_maestro_eldaniels_v2.txt` updates are deliberate: during inbox processing, signal
  (don't edit) the sections it would touch. La V1 privada vive en
  `~/.agents/perfil_maestro_privado.md`.
- Core criterion in `proyectos/P#/*.txt` and the repo philosophy are eldaniels' living
  thought — don't rewrite/restructure them; appending new documented, verified experience is
  the normal operation (see `CONTRIBUTING.md` for what can change freely).
