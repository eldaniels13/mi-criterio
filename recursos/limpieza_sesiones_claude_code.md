# Limpieza de sesiones vacías de Claude Code

> Referencia de máquina (`fibonacci`). No es contenido de repo: opera sobre
> `~/.claude/projects/`. Script canónico: `.claude/scripts/limpiar_sesiones_vacias.py`.

## El problema

Claude Code crea `~/.claude/projects/<slug-del-cwd>/<session-id>.jsonl` **al arrancar**,
antes del primer prompt, y no lo borra si la sesión termina sin escribir nada. Se acumulan
por abrir `claude` y salir, por `/clear` o `/resume` (que generan ID nuevo) y por sesiones
que lanza un hook en segundo plano.

Medido 2026-10-04: 22 sesiones vacías (≈0,7 MB) sobre 154 — el **14 % de las entradas de
`/resume`**, pero solo **1,1 % de los bytes**. El disco es ruido; **el coste real es `/resume`**:
aparecen mezcladas con las reales, y algunas incluso con título autogenerado, así que parecen
sesiones buenas que abren en nada.

## Qué es una sesión "vacía"

Un `.jsonl` **sin ninguna línea `type=user` ni `type=assistant` sin `isMeta`** — es decir, sin
ningún mensaje real. Solo tiene metadato: `mode`, `permission-mode`, `system`, `attachment`
(contexto que inyectan los hooks al iniciar), `cost-state`, `last-prompt`, `ai-title`, etc.

Criterio **estricto y conservador**: una sesión con un prompt de usuario pero sin respuesta
(4 detectadas en mi-criterio) **no es vacía y no se toca**.

## Qué NO se toca (nunca)

- La **sesión activa**: ids leídos de `~/.claude/sessions/*.json` (fuente autoritativa de
  sesiones abiertas, con `sessionId` y `cwd`).
- Archivos modificados en los últimos **15 min** (`--min-edad-min`): cubre la ventana entre
  crear el `.jsonl` y registrarse como activa.
- El proyecto del **observer de claude-mem**
  (`-home-eldaniels--claude-mem-observer-sessions`, cwd `~/.claude-mem/observer-sessions`):
  es del plugin, no del usuario. Claro indicio de que lo gestiona solo: su carpeta pasó de
  ~120 a 91 `.jsonl` en horas (reaper propio de claude-mem).

## Uso

```sh
# 1) Reporte (dry-run, por defecto): no borra nada.
#    Muestra, por archivo, "0 mensajes" + de qué tipos: prueba de que solo hay metadato.
python3 ~/Codes/mi-criterio/.claude/scripts/limpiar_sesiones_vacias.py

# 2) Borrado reversible: respalda y luego borra.
python3 ~/Codes/mi-criterio/.claude/scripts/limpiar_sesiones_vacias.py \
  --ejecutar --backup ~/.local/share/claude-sessions-backup

# 3) Cuando estés seguro, tira el respaldo (0,6 MB):
#    rm -rf ~/.local/share/claude-sessions-backup/<sello>
```

Flags: `--ejecutar` (borra), `--backup DIR` (copia .jsonl + carpeta hermana a
`DIR/<fecha>/` antes de borrar; si la copia falla, no borra), `--min-edad-min N`
(default 15), `--min-age-dias N` (default 0; útil si algún día se automatiza),
`--incluir-observer` (no recomendado), `--silencioso` (salida mínima, exit 0 siempre).

Borra el `.jsonl` **y su subcarpeta hermana** `<id>/` (`tool-results/hook-*-systemMessage.txt`)
si existe. Idempotente. Nunca imprime el contenido de las transcripciones: solo rutas y conteos.

### Por qué `--ejecutar` no puede llevarse nada valioso

- **Doble prueba**: el dry-run lista cada archivo con `0 mensajes` y el desglose de `type`
  (solo `mode`/`permission-mode`/`system`/`attachment`/`last-prompt`/`cost-state`/`ai-title`/
  `agent-name`/`file-history-snapshot`/`agent-setting`). `last-prompt` en estas sesiones
  **no lleva texto** (solo `leafUuid`), y los `attachment` son salida de hooks regenerable.
- **Reversible**: `--backup` copia antes de borrar; si la copia falla, ese archivo no se borra.
- **Conservador**: una sesión con *cualquier* mensaje real —incluido "usuario escribió pero
  no hubo respuesta"— **no entra nunca** en la lista. Solo borra cuando hay `0` de ambos tipos.
- **Guards vivos**: sesión activa (`~/.claude/sessions/*.json`) y archivos modificados en
  los últimos 15 min quedan fuera, siempre.

**Opcional — comando corto.** Añadir a `~/.zshrc` (y fila en
`proyectos/P2/COSMIC_setup_custom.md` §13.1):

```sh
alias limpiar-sesiones='python3 ~/Codes/mi-criterio/.claude/scripts/limpiar_sesiones_vacias.py'
```

## Hallazgo: claude-mem NO se arregla con esto

Verificado en `worker-service.cjs` (v12.1.0) y en `~/.claude-mem/claude-mem.db`:

- claude-mem **no indexa por `.jsonl`**; indexa por hooks (`UserPromptSubmit → session-init`).
  Una sesión vacía nunca dispara `session-init`, así que **no entra al índice vectorial (Chroma)**.
- Lo único que hace una sesión vacía es que su `SessionEnd` corre `session-complete`, que
  inserta una **fila vacía en `sdk_sessions`** (SQLite; verificado: 524 filas, 357 sin
  `user_prompt`). Es metadato del session-store, no del buscador.

**Consecuencia:** borrar los `.jsonl` no limpia esas filas (las crea claude-mem, no el archivo).
La contaminación de claude-mem es ortogonal y menor. Si algún día molesta en su viewer, es tarea
aparte sobre claude-mem, no sobre `~/.claude/projects`.

## Prevención (menos generación, menos limpieza)

- Consultas rápidas sin abrir sesión interactiva: `claude -p "consulta"`.
- Para retomar: `/resume` en vez de abrir una sesión nueva.
- Correr el script cuando `/resume` se ensucie (por volumen: cada 2-4 semanas basta).

## Referencias

- `.claude/scripts/limpiar_sesiones_vacias.py` — implementación.
- `proyectos/P2/COSMIC_setup_custom.md` §13 — catálogo de comandos custom de `fibonacci`.
