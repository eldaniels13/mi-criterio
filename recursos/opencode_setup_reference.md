# OpenCode — Setup y personalización · eldaniels

> **Qué es este archivo.** Referencia versionada del setup de OpenCode en `fibonacci`
> (Arch Linux / COSMIC DE): atajos de teclado, agentes (colores + descripciones),
> variantes de esfuerzo, auto-compactación, y la consolidación de datos/config dentro
> de `mi-criterio`. La config real vive en `.agents/opencode/config/` (gitignored);
> este doc es la copia versionada y el criterio de restauración.
>
> **Generado:** 2026-09-10 · **Actualizado:** 2026-11-22 (§7 modelo auxiliar)
> **Host:** fibonacci (Dell Latitude 5400)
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
- Drift V2 detectado 2026-11-22: **V2 no trae `scout`** (`/v2/docs/agents`), pero `opencode.jsonc`
  lo declara en `agent:` sin `mode` → en V2 eso lo crea como agente **primary** vacío. Decidir si
  se borra o se define como `subagent` real. Mismo doc §2 describe variantes Anthropic como
  `high/max`; el catálogo actual de Haiku 5.5 declara `none/low/medium/high/xhigh/max`.

---

## 7 · Modelo auxiliar permanente (2026-11-22)

> Origen: `inbox/22-11-26_captura_modelo-auxiliar-opencode.md`. Los datos de esta sección se
> re-verificaron contra el catálogo vivo (`opencode models`, OpenCode v2.2.5) el 2026-11-22: el
> texto de origen llegó con los precios corruptos (zsh expandió `$0.14` a `/usr/bin/zsh.14`) y con
> cuatro afirmaciones falsas. **Esta sección manda sobre el texto de origen.**

### 7.1 · Criterio de tres niveles

| Nivel | Uso | Qué no debe hacer |
|---|---|---|
| Auxiliar (micro) | duda incidental: un flag, una sintaxis, un error de una línea, "¿qué hace X?" | editar archivos, decidir arquitectura, leer medio repo |
| Ligero | explicar un bloque de código, comparar dos opciones, un fragmento | razonamiento multi-paso largo |
| Principal | arquitectura, refactors, análisis, decisiones | gastar contexto en preguntas de una línea |

Regla: **el modelo principal no paga lo que un Flash resuelve.** El ahorro no es solo dinero: una
pregunta lateral mete tokens en un contexto que luego hay que arrastrar y compactar.

El mismo Flash sirve para el gatekeeper de riesgo de la nota "Jev" del `ToDo_global` (clasificar
riesgo antes de una acción destructiva): un modelo barato, dos usos.

### 7.2 · Catálogo verificado (OpenCode Go, 2026-11-22)

USD por millón de tokens.

| Modelo | `id` (provider `opencode-go`) | Entrada | Salida | Caché lectura | Variantes |
|---|---|---|---|---|---|
| Muse Spark 1.3 Contributor | `muse-spark-1.3-contributor` | 0.10 | **0.20** | 0.002 | minimal→xhigh |
| Claude Haiku 5.5 | `claude-haiku-5-5` | 0.10 | 0.50 | 0.010 | none→max |
| GPT-6 Luna | `gpt-6-luna` | 0.10 | 0.50 | 0.010 | none→max |
| MiMo-V2.6-Flash | `mimo-v2.6-flash` | 0.14 | 0.28 | 0.0028 | ninguna |
| Qwen3.8 Flash | `qwen3.8-flash` | 0.15 | 0.47 | 0.016 | none/low/medium/xhigh |
| GLM-5.3-Flash | `glm-5.3-flash` | 0.15 | 0.50 | 0.030 | low/high/max |
| DeepSeek V4.1 Flash | `deepseek-v4.1-flash` | 0.15 | 0.60 | 0.003 | low/high/max |
| MiniMax M3.1 Flash | `minimax-m3.1-flash` | 0.15 | 0.60 | 0.015 | low→max |

Tier de contexto: Haiku 5.5 y Luna duplican entrada/salida al pasar 100K y 272K respectivamente.

Gratis en el mismo provider (0/0): `hy4-flash-free`, `iceman-contributor-free`, `beam-free`.
Local (`ollama`): `qwen2.5-coder:1.5b`, `deepseek-coder:6.7b` — coste marginal ~0 y los datos no
salen de fibonacci.

Dos lecturas que la tabla del origen no hacía:

- **La caché de lectura pesa más que la salida.** Un auxiliar que ve el contexto de la sesión paga
  sobre todo entrada cacheada: MiMo 0.0028 vs GLM 0.030 — 10× de diferencia con tarifa nominal
  casi idéntica.
- **Salida más barata no significa más rápido ni mejor.** Eso lo decide el benchmark (§7.5).

### 7.3 · Correcciones al texto de origen

| Afirmación | Estado |
|---|---|
| Existe `/ask` nativo y no contamina el historial | ❌ En V2 el comando es **`/btw <pregunta>`** (`/v2/docs/cli/tui`). Mismo comportamiento: usa contexto y modelo de la sesión, abre la respuesta en un diálogo (`C` copia) y no se añade a la conversación. |
| No permite elegir otro modelo para esa pregunta | ✅ correcto — `/btw` usa el modelo de sesión. Ese hueco lo cubre §7.4. |
| Muse Spark 1.3 Contributor es promo regional; no depender de ella | ⚠️ existe en el catálogo y es la salida más barata (0.1/0.2), pero sin SLA: sirve para probar, no como única dependencia. |
| DeepSeek V4.1 Flash cambia de precio por horario (0.15–0.30 / 0.60–1.20) | ❌ no aparece en el catálogo. Real: 0.15/0.60 en `opencode-go`, 0.12/0.48 en `opencode`. |
| "Haiku 5.5 Flash V4.1" (nota Jev del ToDo) | ❌ modelo inexistente: mezcla dos. |
| Elegir Flash baja el consumo eléctrico de la laptop | ❌ corre remoto. Baja coste del proveedor y latencia; para electricidad local, Ollama. |

### 7.4 · `/aux` — comando con modelo fijo

`/btw` no permite cambiar de modelo, así que el auxiliar permanente necesita comando propio.
Archivo real (gitignored; se recrea con este bloque): `~/.config/opencode/commands/aux.md`.

```md
---
description: Consulta rápida a modelo auxiliar (barato, solo lectura, sesión hija)
agent: plan
model: opencode-go/mimo-v2.6-flash
subagent: true
---

Responde en español, en 8 líneas o menos, sin preámbulo y sin proponer refactors.
Si para responder hay que leer o modificar archivos del repo, dilo en una línea y no lo hagas.

$ARGUMENTS
```

Por qué así:

- `model:` con el ID exacto del catálogo, no el nombre comercial. Cambiar de auxiliar = una línea.
- `agent: plan` → solo lectura: un Flash no toca el repo por accidente.
- `subagent: true` → sesión hija en segundo plano; el padre conserva su agente **y su modelo**
  (`/v2/docs/commands#background`). Sin esto el override puede quedarse pegado a la sesión.
- Sin `#variante` porque MiMo no declara ninguna. En los modelos que sí (Haiku, Qwen, GLM,
  DeepSeek), añadir `#low` o `#none` es la palanca real de ahorro (§7.6).

| | historial | modelo | toca archivos |
|---|---|---|---|
| `/btw` | no | el de la sesión | no |
| `/aux` | sí (mensaje de la sesión hija) | el del comando | no (`plan`) |

Convención: `/btw` para "no quiero ni rastro"; `/aux` cuando la respuesta debe quedar en el hilo o
cuando el modelo principal es caro.

### 7.5 · Benchmark que decide (no elegir por precio)

10 preguntas reales de una sesión de programación, idénticas para cada candidato (MiMo Flash, Qwen
Flash, GLM Flash, Haiku 5.5 y `muse-spark` si sigue disponible):

1. Sintaxis o flag puntual ("¿qué hace `git rebase --onto`?").
2. Interpretar un error de compilador.
3. Explicar una función de 20 líneas.
4. Comparar dos enfoques con una restricción.
5. Una decisión pequeña con criterio ("¿esto va en el doc o en el ToDo?").

Medir por pregunta: latencia percibida, tokens de entrada/salida (plugin `usage.tsx`), ¿hizo falta
repreguntar?, corrección de la respuesta, y cuota consumida en OpenCode Go.

Criterio de cierre: gana el más barato que **no** obligue a repreguntar. Si empatan, gana el que
declare variante de razonamiento baja (más control fino del gasto).

### 7.6 · La palanca es el esfuerzo, no el modelo

En V2 las variantes son el selector de esfuerzo (§3). Un Flash con `#max` puede gastar más tokens
de razonamiento que un Haiku con `#none`. Para el auxiliar, el default correcto es la variante más
baja que siga respondiendo bien; se sube solo si el benchmark lo pide.

### 7.7 · Qué no resuelve

- Electricidad local: todo esto corre remoto (§7.3).
- Privacidad: el contexto sale de la máquina. Datos sensibles → Ollama local.
- Verificación: ninguna tarifa dice si el modelo sirve. Hasta que corra §7.5, el modelo de `/aux`
  es una hipótesis razonable, no un hecho medido.

---

## Tags

`#opencode #keybinds #agentes #variants #auto-compaction #modelo-auxiliar #arch-linux #cosmic-de #mi-criterio`
