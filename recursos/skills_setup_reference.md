# Skills cross-AI — setup y referencia · eldaniels

> **Qué es este archivo.** Referencia versionada de la gestión de *skills* (agent skills)
> multi-agente vía `npx skills` (skills.sh) en `fibonacci`. El contenido real de las skills
> vive en `.agents/skills/` (gitignored); este doc es la copia versionada del criterio:
> layout, symlinks por agente, fuentes, privacidad y caveat de seguridad.
>
> **Generado:** 2026-09-13 · **Host:** fibonacci (Dell Latitude 5400)
> **Comando:** `npx skills add mattpocock/skills` · **Scope:** proyecto · **Método:** symlink

---

## 0 · Qué se instaló (2026-09-13)

`npx skills add mattpocock/skills` instaló **37 skills** de ingeniería en scope *proyecto*,
método *symlink*, para `mi-criterio`. Se sumaron a las 13 preexistentes de `Leonxlnx/taste-skill`
→ **50 skills** en total.

| Fuente | Skills | Estado |
|---|---|---|
| `mattpocock/skills` | 37 | instaladas 2026-09-13 |
| `Leonxlnx/taste-skill` | 13 | preexistentes (brandkit, design-taste, etc.) |
| **Total** | **50** | registradas en `skills-lock.json` |

`npx skills` preguntó a qué agentes instalar (15 disponibles) y detectó el resto de forma
automática. El resumen de seguridad del propio instalador marcó algunas skills en riesgo
alto/medio (ver §5) — el instalador **no** las bloquea, solo las señala.

---

## 1 · Layout: fuente canónica + symlinks por agente

El instalador deja el contenido en **un** directorio y expone el resto como symlinks. Los
agentes "universal" leen directo de `.agents/skills/`; los demás reciben symlink.

| Ruta | Rol | Contenido | Git |
|---|---|---|---|
| `.agents/skills/` | **fuente canónica** | 50 skills reales | gitignored (`.agents/`) |
| `.claude/skills/` | symlinks Claude Code | 50 symlinks | gitignored (`.claude/skills/`) |
| `.hermes/skills/` | symlinks Hermes Agent | 37 symlinks | gitignored (`.hermes/`) |
| `skills/` (raíz) | symlinks OpenClaw (project-level) | 37 symlinks | gitignored (`skills/`) |
| `skills-lock.json` | lockfile (fuente + hash por skill) | 50 entradas | gitignored |

Notas:

- `.agents/skills/` es la única copia con contenido. Borrar ese dir rompe todos los symlinks.
- Los agentes "universal" (Amp, Cline, Codex, Cursor, Droid, Gemini CLI, GitHub Copilot,
  Kilo Code, Kimi Code CLI, Warp, Zed) **no** necesitan symlink propio: leen `.agents/skills/`.
- `.claude/skills/` se ignora por subdirectorio a propósito, porque `.claude/` tiene hermanos
  **versionados** (`.claude/commands/`, `.claude/scripts/`, `.claude/settings.json`). `.hermes/`
  no tiene contenido versionado → se ignora completo.

---

## 2 · Fuentes y lockfile

`skills-lock.json` (raíz, gitignored) registra por skill: `source`, `sourceType` (`github`),
`skillPath` dentro del repo fuente, y `computedHash` (sha256) para detectar drift. Es el
manifiesto de reinstalación; **no** se versiona (puede revelar rutas internas de terceros,
aunque no es secreto).

```bash
# Ver fuentes registradas
grep -oE '"source": "[^"]+"' skills-lock.json | sort | uniq -c
```

---

## 3 · Privacidad (.gitignore)

`mi-criterio` es un repo **público**. Las skills y su estado de agente son locales, no
criterio publicable. `.gitignore` bloquea:

```
.agents/          # fuente canónica de skills + config opencode
.claude/skills/   # symlinks Claude Code
.hermes/          # symlinks + estado Hermes Agent
skills/           # symlinks OpenClaw (raíz)
skills-lock.json  # lockfile
```

`skills/` va **sin anclar** a propósito: ignora cualquier dir `skills/` en el repo. No hay
ningún dir `skills/` versionado (el único match cercano, `proyectos/P6/cv/skills_master.md`,
es un **archivo**, no un dir). Si algún día se quiere versionar un `skills/` legítimo, se
niega con `!ruta/skills/`.

---

## 4 · Criterio de curaduría: minimalismo funcional

Decisión de eldaniels (2026-09-13): instalar **amplio** (37 de golpe) y **podar conforme al
uso**. La intención no es acumular, sino llegar a un conjunto mínimo que realmente se use.
Varias skills son específicas de TypeScript/Node (`setup-ts-deep-modules`,
`migrate-to-shoehorn`, `scaffold-exercises`, `setup-pre-commit`) y probablemente no apliquen
a este repo — candidatas naturales a poda.

Pendiente: probar poco a poco y retirar las que no aporten (ver `ToDo_global_eldaniels.md`
§ SKILLS CROSS-AI).

---

## 5 · Caveat de seguridad

El instalador corrió evaluaciones (Gen / Socket / Snyk) y marcó:

| Skill | Gen | Socket | Snyk |
|---|---|---|---|
| `code-review` | Med Risk | 0 alerts | **High Risk** |
| `writing-shape` | Safe | 0 alerts | **High Risk** |
| `claude-handoff` | Med Risk | 0 alerts | Low Risk |
| `implement-spec` | Safe | **1 alert** | Low Risk |
| `resolving-merge-conflicts` | Safe | 0 alerts | Med Risk |
| `setup-matt-pocock-skills` | Safe | 0 alerts | Med Risk |
| `to-tickets` | Safe | 0 alerts | Med Risk |
| `triage` | Safe | 0 alerts | Med Risk |
| `wayfinder` | Safe | 0 alerts | Med Risk |

El resto salió Safe / Low Risk. **Ninguna está bloqueada**; revisar el `SKILL.md` de las
marcadas antes de usarlas. Las skills corren con permisos completos del agente.

---

## 6 · Reinstalación / actualización

```bash
# Reinstalar todas las fuentes del lockfile
npx skills add mattpocock/skills

# Otras fuentes ya presentes
npx skills add Leonxlnx/taste-skill

# Actualizar skills instaladas
npx skills update
```

Tras cualquier `add`/`update`, re-verificar que los dirs de §3 siguen ignorados:

```bash
git check-ignore -v .hermes/skills/ask-matt skills/ask-matt skills-lock.json .agents/skills/ask-matt
git status --short   # no debe listar .hermes/ ni skills/
```

---

## 7 · Inventario (37 skills de mattpocock)

**Ingeniería / código**
`code-review` · `codebase-design` · `diagnosing-bugs` · `domain-modeling` · `implement` ·
`implement-spec` · `improve-codebase-architecture` · `prototype` · `tdd` ·
`resolving-merge-conflicts` · `setup-ts-deep-modules` · `migrate-to-shoehorn` ·
`setup-pre-commit`

**Planificación / tickets / triage**
`to-spec` · `to-tickets` · `triage` · `wayfinder` · `setup-matt-pocock-skills` ·
`to-questionnaire` · `ask-matt`

**Interrogación / decisiones**
`grilling` · `grill-me` · `grill-with-docs` · `wait-what`

**Investigación / aprendizaje**
`research` · `teach` · `scaffold-exercises`

**Escritura**
`writing-for-agents` · `writing-beats` · `writing-fragments` · `writing-shape`

**Sesión / handoff / utilidades**
`handoff` · `claude-handoff` · `retro` · `wizard` · `loop-me` ·
`git-guardrails-claude-code`

---

## Tags

`#skills #agent-skills #npx-skills #mattpocock #cross-ai #claude-code #opencode #hermes
#openclaw #gitignore #privacidad #mi-criterio`
