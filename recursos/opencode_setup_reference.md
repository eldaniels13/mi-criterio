# OpenCode — Setup y personalización · eldaniels

> **Qué es este archivo.** Referencia versionada del setup de OpenCode en `fibonacci`
> (Arch Linux / COSMIC DE): atajos de teclado, agentes (colores + descripciones),
> variantes de esfuerzo, auto-compactación, y la consolidación de datos/config dentro
> de `mi-criterio`. La config real vive en `.agents/opencode/config/` (gitignored);
> este doc es la copia versionada y el criterio de restauración.
>
> **Generado:** 2026-09-10 · **Host:** fibonacci (Dell Latitude 5400)
> **OpenCode:** 1.18.29 · **Schema keybinds:** `https://opencode.ai/tui.json`
> **Schema config:** `https://opencode.ai/config.json`

---

## 0 · Consolidación de datos dentro del repo (2026-09-10)

OpenCode guarda todo en un SQLite global más la config en el home. Se movieron al repo
y se dejaron symlinks, para que nada agent-related viva en el root de `/home/eldaniels`.

| Antes | Ahora (real) | Symlink |
|---|---|---|
| `~/.local/share/opencode` | `~/Codes/mi-criterio/.agents/opencode/data` | `~/.local/share/opencode → …/data` |
| `~/.config/opencode` | `~/Codes/mi-criterio/.agents/opencode/config` | `~/.config/opencode → …/config` |

Hechos verificados:

- Mismo filesystem (`/dev/mapper/vg0-lv_home`) → `mv` instantáneo.
- `.agents/` está en `.gitignore` (línea 124) → `opencode.db`, `auth.json` y `-wal/-shm`
  **no** se commitean. Este doc es la única parte versionada.
- WAL checkpoint previo al `mv`: `PRAGMA wal_checkpoint(TRUNCATE);` → `busy=0`.
- `PRAGMA integrity_check;` tras el re-anclaje → `ok`.
- Las `tui.json` / `opencode.jsonc` viajaron dentro del `mv` (el directorio completo se mueve).

**Sesiones sueltas re-ancladas** al proyecto mi-criterio
(`project_id = bc06ae38332b652c49fe8e434703020fea16c380`, `directory = /home/eldaniels/Codes/mi-criterio`):

| session id |
|---|
| `ses_f80992e03ffeE18OBjk6Bv1es2` |
| `ses_f81ad0890ffej30XQGGZwA7OyS` |
| `ses_f8c5df880fferBtJgXUs1nstQu` |

Sesiones que quedaron en `project_id = global` (fuera de alcance, correcto): TME Glass
Americas y 2 de `/tmp/opencode-tooluse-test`.

### Restaurar el setup (si se pierde el symlink o en otra máquina)

```bash
# 0. Cerrar TODAS las instancias de opencode
pgrep -x opencode && echo "STILL RUNNING - ABORT" || echo "OK - opencode closed"

# 1. Checkpoint del WAL (recomendado antes de mover)
sqlite3 ~/.local/share/opencode/opencode.db "PRAGMA wal_checkpoint(TRUNCATE);"

# 2. Mover data + config al repo
mkdir -p ~/Codes/mi-criterio/.agents/opencode
mv ~/.local/share/opencode ~/Codes/mi-criterio/.agents/opencode/data
mv ~/.config/opencode    ~/Codes/mi-criterio/.agents/opencode/config

# 3. Symlinks de vuelta
ln -s ~/Codes/mi-criterio/.agents/opencode/data   ~/.local/share/opencode
ln -s ~/Codes/mi-criterio/.agents/opencode/config ~/.config/opencode
```

---

## 1 · Atajos de teclado (`tui.json`)

Los keybinds viven en un archivo aparte — `~/.config/opencode/tui.json` — **no** en
`opencode.json`. Se fusionan con los defaults: solo se declara lo que cambia.
El `leader` es `ctrl+x` (default de OpenCode), así que `ctrl+x s` = pulsar `ctrl+x`
y luego `s` dentro de `leader_timeout`.

**Contenido actual:**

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

**Mapa resultante:**

| Acción | Tecla | Nota |
|---|---|---|
| Lista de sesiones | `ctrl+x s` | rebind (default era `ctrl+x l`) |
| Lista de modelos | `ctrl+x m` | default |
| Lista de variantes / esfuerzo | `ctrl+x v` | bind nuevo (`variant_list` no tenía default) |
| Lista de agentes + subagentes | `ctrl+x a` | default |
| Proveedor de modelo | `ctrl+x p` | movido (default era `ctrl+a`) |
| Nueva sesión | `ctrl+x n` | default |
| Compactar sesión | `ctrl+x c` | default |
| Timeline de sesión | `ctrl+x g` | default |
| Exportar sesión | `ctrl+x x` | default |
| Ciclar variante (rápido) | `ctrl+t` | default (`variant_cycle`), sin cambio |
| Deshacer / Rehacer | `ctrl+-` / `ctrl+.` | defaults (y `super+z` / `super+shift+z`) |
| `status_view` | — | desactivado (`"none"`) para liberar `<leader>s` |

Decisiones:

- **No** se tocó `ctrl+z`: es el suspend POSIX del terminal. Se prefiere adaptarse a los
  defaults (`ctrl+-` / `ctrl+.`) antes que romper un estándar de Linux.
- `ctrl+e` se descartó como ciclador de variante: choca con `input_line_end`
  (fin de línea al editar el prompt, estilo emacs). Se mantiene `ctrl+t`.
- `ctrl+x` se conserva como leader por minimalismo; el esquema de 3 letras
  (`ctrl+x s/m/v/a/p`) es la única capa de personalización.

---

## 2 · Agentes: colores y descripciones

OpenCode trae 2 agentes primarios (**build**, **plan**) y 3 subagentes
(**general**, **explore**, **scout**). `ctrl+x a` (`agent_list`) abre el menú completo
con descripción y color de cada uno. `tab` / `shift+tab` (`agent_cycle`) **solo** ciclan
los primarios — no es lo mismo que la lista.

Overrides en `opencode.jsonc` (se fusionan con los defaults; solo cambia color y descripción):

```jsonc
{
  "agent": {
    "build":   { "color": "primary", "description": "Desarrollo: edita archivos, ejecuta comandos, acceso total." },
    "plan":    { "color": "info",    "description": "Planea y analiza sin modificar nada (solo lectura)." },
    "general": { "color": "success", "description": "Subagente general: investigación y tareas multi-paso en paralelo." },
    "explore": { "color": "warning", "description": "Subagente de solo lectura: explora rápido el repo/codebase." },
    "scout":   { "color": "accent",  "description": "Subagente de solo lectura: investiga docs externas y dependencias." }
  }
}
```

Si el texto de descripción no aparece al posicionarse sobre un agente, es limitación de
la TUI (no configurable); el color sí es configurable vía `color`.

---

## 3 · Variantes de esfuerzo (`ctrl+x v` / `ctrl+t`)

En OpenCode las **variants SON el selector de esfuerzo de razonamiento**. No se crean
custom salvo que un proveedor no traiga ninguna y el backend soporte el parámetro.
Regla acordada: **respetar siempre las variantes nativas del proveedor.**

| Proveedor | Variantes nativas |
|---|---|
| Anthropic | `high` (default), `max` |
| OpenAI | `none`, `minimal`, `low`, `medium`, `high`, `xhigh` |
| Google | `low`, `high` |
| Ollama local (qwen/deepseek) | ninguna → el menú no muestra opciones (el backend no soporta `reasoningEffort`) |

Para definir custom (solo si aplica) se usa `provider.<p>.models.<m>.variants` en
`opencode.json`. Ejemplo ilustrativo:

```jsonc
{ "provider": { "openai": { "models": { "gpt-5": { "variants": {
  "low": { "reasoningEffort": "low" },
  "max": { "reasoningEffort": "xhigh" }
} } } } } }
```

---

## 4 · Auto-compactación

Controlada por `compaction` en `opencode.json` (no en `tui.json`):

```jsonc
{ "compaction": { "auto": true, "prune": false, "reserved": 10000 } }
```

- **`auto`** (default `true`): cuando el contexto está a punto de llenarse, el agente
  oculto `compaction` resume la conversación *in-place* y la sesión **continúa**. Es el
  mismo mecanismo que el manual `ctrl+x c` (`session_compact`), pero disparado solo.
- **`prune`** (default `false`): si se activa, además borra tool-outputs viejos.
- **`reserved`** (default `10000`): buffer de tokens que deja libre para no desbordar
  durante la compactación.

Aclaración importante: `session_compact` **no** borra ni limpia la sesión (tampoco lo
hace `/compact` de Claude Code). Para empezar limpio se usa `ctrl+x n` (`session_new`).

---

## 5 · Verificación

```bash
opencode debug config                 # exit 0 = config válida
cat ~/.config/opencode/tui.json       # atajos vigentes
ls -ld ~/.config/opencode ~/.local/share/opencode   # deben ser symlinks -> mi-criterio
```

En la TUI: `ctrl+x s` / `m` / `v` / `a` / `p`, `ctrl+t` cicla variante, `ctrl+x a`
muestra los 5 agentes con color y descripción, `status_view` no responde.

---

## 6 · Pendiente

- Investigar/crear agentes (subagentes) propios alineados a las lentes P1–P8.
  Prompt de investigación listo en el handoff `inbox/10-09-26_handoff_opencode-keybinds.md`.
- Verificar que `cosmic-term` no intercepte `ctrl+x` ni `ctrl+t`.

---

## Tags

`#opencode #keybinds #agentes #variants #auto-compaction #arch-linux #cosmic-de #mi-criterio`
