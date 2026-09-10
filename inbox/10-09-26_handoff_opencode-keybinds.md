# 10-09-26 — Handoff: OpenCode keybinds + consolidación data/config en el repo

**Fecha de corte:** 2026-09-10 · **Herramienta:** OpenCode
**Lente(s):** P2 principal × P8
**Estado global:** 🟡 parcial — config y migración ✅, agentes propios pendientes

---

## 1 · Objetivo y motivación

**Objetivo:** personalizar los atajos de OpenCode y consolidar todo lo agent-related
(data + config) dentro de `mi-criterio`, sacándolo del root de `/home/eldaniels`.

**Motivación — por qué, no sólo qué:** el 30-08-26 se perdió una sesión de backup por
fragmentación de proyectos OpenCode (unas ancladas a `/home/eldaniels`, otras a
mi-criterio). Se quería una sola fuente de verdad dentro del repo, y atajos memorables
en vez de defaults dispersos.

| Driver | Detalle |
|---|---|
| Soberanía de datos | nada de OpenCode debe vivir en el root del home |
| Ergonomía | esquema `ctrl+x` + letra para listas/menús |
| Paridad con Claude Code | `session_compact` ≈ `/compact`; variantes ≈ esfuerzo |

---

## 2 · Estado real verificado al cerrar

| Componente | Estado | Verificado cómo |
|---|---|---|
| `tui.json` (keybinds) | ✅ | `opencode debug config` exit 0; archivo en `.agents/opencode/config/` |
| `opencode.jsonc` bloque `agent` | ✅ | debug config mostró color+description de build/plan/general/explore/scout |
| Symlinks data/config | ✅ | `ls -ld` → `-> …/mi-criterio/.agents/opencode/{data,config}` |
| DB integrity | ✅ | `PRAGMA integrity_check;` → `ok` |
| 3 sesiones re-ancladas | ✅ | SELECT confirmó `project_id=bc06ae38…` y `directory=/home/eldaniels/Codes/mi-criterio` |
| Ciclado de variante en vivo | 🟡 | no probado en TUI con un modelo con variantes |
| Descripción en hover de agentes | 🟡 | depende de la TUI; no confirmado visualmente |

**Lo que NO quedó resuelto:** no se probó interactivamente `ctrl+x v`/`ctrl+t` ni que
`cosmic-term` deje pasar `ctrl+x`. Los agentes propios (P1–P8) no se crearon.

---

## 3 · Archivos tocados — con ruta verificada

| Ruta | Acción | Qué cambió y por qué |
|---|---|---|
| `recursos/opencode_setup_reference.md` | creado | doc versionada: keybinds, agentes, variantes, auto-compactación, migración |
| `ToDo_global_eldaniels.md` | modificado | sección OPENCODE: hechos + pendiente de agentes |
| `inbox/10-09-26_handoff_opencode-keybinds.md` | creado | este handoff |
| `_index.md` | modificado | handoff en Capa 1 + recurso en Soporte |
| `.agents/opencode/config/tui.json` | creado | keybinds (real, gitignored vía `.agents/`) |
| `.agents/opencode/config/opencode.jsonc` | modificado | bloque `agent` (colores + descripciones) |

**Cambios fuera del repo:**

- `~/.local/share/opencode` → symlink a `~/Codes/mi-criterio/.agents/opencode/data`
- `~/.config/opencode` → symlink a `~/Codes/mi-criterio/.agents/opencode/config`
- SQLite `session`: UPDATE de `project_id`/`directory`/`path` de 3 sesiones
- `~/.local/share/opencode/opencode.db` movido a `.agents/opencode/data/opencode.db`
- WAL checkpoint `TRUNCATE` (busy=0) antes del `mv`

---

## 4 · Evaluado y descartado

| Opción / intento | Veredicto | Razón |
|---|---|---|
| `session_switch` / `model_switch` / `model_switch_variable` como keybinds | ❌ descartado | no existen en el schema `tui.json`; se usa lista/menú (`session_list`, `model_list`, `variant_list`) |
| leader = `ctrl+l` para lograr `ctrl+l+s/m/v` | ❌ descartado | se prefirió conservar `ctrl+x` (minimalismo); mismo esquema de 3 letras con `ctrl+x` |
| `ctrl+z` como undo | ❌ descartado | es suspend POSIX del terminal; se acepta `ctrl+-`/`ctrl+.` |
| `ctrl+e` para ciclar variante | ❌ descartado | choca con `input_line_end` (fin de línea, estilo emacs); se deja `ctrl+t` |
| `status_view` en `<leader>s` | 🔶 sacrificado | se puso `"none"` para liberar `s` a `session_list` |
| Crear variantes custom low/mid/high/max | ❌ descartado | se respetan las nativas del proveedor; Ollama local no soporta `reasoningEffort` |
| Instalar agentes de terceros | ⚠️ diferido | falta investigación de seguridad/estabilidad (ver §8) |

**Suposiciones que resultaron falsas:** que `ctrl+e` estaba libre (lo ocupa
`input_line_end`); que `session_switch` existía como keybind.

---

## 5 · Decisiones tomadas

- [x] Leader = `ctrl+x` (default) — *porque* minimalismo y no romper músculo estándar.
- [x] Listas con esquema de 3 letras: `ctrl+x s/m/v/a/p`.
- [x] `status_view` desactivado — *porque* libera `<leader>s`.
- [x] Deshacer se queda en defaults (`ctrl+-`/`ctrl+.`) — *porque* `ctrl+z` es estándar Linux.
- [x] No crear variantes custom — *porque* cada proveedor ya trae las suyas.
- [x] Data/config de OpenCode dentro del repo vía symlinks — *porque* soberanía + una sola fuente de verdad.
- [ ] Crear agentes propios P1–P8 — falta la investigación de §8.

**Punto ciego `[!]`:** se diseñó el esquema de atajos antes de probar en vivo que
`cosmic-term` deja pasar `ctrl+x`; verificar antes de darlo por cerrado.

---

## 6 · Siguientes pasos

1. [ ] Correr en `cosmic-term`: `cd ~/Codes/mi-criterio && opencode` y probar
   `ctrl+x s`/`m`/`v`/`a`/`p`, `ctrl+t`, `status_view`, y la descripción de agentes en `ctrl+x a`.
2. [ ] Investigar agentes open-source con el prompt de §8 (seguros/estables).
3. [ ] Crear subagentes propios alineados a las lentes P1–P8 en `~/.config/opencode/agents/`.

**Bloqueadores:** ninguno duro.
**Riesgo mayor:** que `cosmic-term` intercepte `ctrl+x`; si pasa, rebind del leader o
ajuste en el terminal.

---

## 7 · Regla de oro para quien retome esto

1. El `tui.json` real vive en `.agents/opencode/config/` (gitignored); editar vía `~/.config/opencode/…`.
2. La config NO se recarga en caliente: reiniciar OpenCode tras cambiarla.
3. Distinguir siempre "diseñado" de "probado en TUI".

---

## 8 · Datos duros a preservar

**`tui.json` (real, en `.agents/opencode/config/tui.json`):**

```json
{
  "$schema": "https://opencode.ai/tui.json",
  "keybinds": {
    "session_list": "<leader>s",
    "variant_list": "<leader>v",
    "model_provider_list": "<leader>p",
    "status_view": "none"
  }
}
```

**Proyecto mi-criterio:** `project_id = bc06ae38332b652c49fe8e434703020fea16c380`
(`worktree = /home/eldaniels/Codes/mi-criterio`).

**Sesiones re-ancladas:** `ses_f80992e03ffeE18OBjk6Bv1es2`,
`ses_f81ad0890ffej30XQGGZwA7OyS`, `ses_f8c5df880fferBtJgXUs1nstQu`.

**Prompt de investigación de agentes (GitHub, para sesión futura):**

```text
Investiga en GitHub repositorios de agentes (subagents) para OpenCode
(https://github.com/anomalyco/opencode) o Claude Code que sean:
1) de código abierto (licencia clara: MIT/Apache-2.0),
2) estables y mantenidos (commits recientes, issues respondidos),
3) seguros (sin exfiltración de datos, sin credenciales, sin PII, sin
   ejecución remota no declarada),
4) útiles para un repositorio personal de conocimiento en español
   ("mi-criterio") y sus lentes: CNC/manufactura, programación C#/.NET/Python,
   energía/sostenibilidad, finanzas personales, geopolitica, filosofia,
   ingeniería/ciencia.

Buscá en: la lista de agentes "Submit a PR" de los docs de OpenCode, listas
"awesome-opencode", el org GitHub opencode-ai, y colecciones conocidas de
subagents de Claude Code. Para cada candidato reporta: nombre, repo/URL, licencia,
última actividad, qué hace, cómo se instala (archivo .md en
~/.config/opencode/agents/ o .opencode/agents/), y una nota de seguridad/riesgo.
No descargues ni instales nada: solo investiga y reporta.
```

---

## 9 · Destino sugerido

**Doc canónico:** `recursos/opencode_setup_reference.md` (creado).
**Actualiza `perfil_maestro`:** no — es stack, no identidad; ya documentado en `recursos/`.
**Código a extraer:** no aplica.
**Insight cross-lens:** la soberanía de datos (P2/P8) aplica igual a herramientas de IA
que a música (Spotify) — el patrón es "extraer y poseer antes de depender".
