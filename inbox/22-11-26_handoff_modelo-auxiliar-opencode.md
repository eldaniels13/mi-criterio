# 22-11-26 — Modelo auxiliar permanente para OpenCode (`/aux`)

**Fecha de corte:** 2026-11-22 · **Herramienta:** OpenCode 2.2.5 (provider `opencode-go`)
**Lente(s):** P2 principal × P8 (coste/energía)
**Estado global:** 🟡 parcial — criterio y catálogo cerrados; comando escrito pero **no ejecutado**

---

## 1 · Objetivo y motivación

**Objetivo:** evaluar e integrar un modelo auxiliar barato y rápido (categoría Claude Haiku) en
el flujo de OpenCode, para que las consultas incidentales no las pague el modelo principal.

**Motivación — por qué, no sólo qué:** cada pregunta de una línea ("¿qué hace este flag?") entra
al contexto del agente principal y luego hay que arrastrarla y compactarla. El coste real no es
solo dinero: es contexto ocupado y decisiones contaminadas por ruido.

| Driver | Detalle |
|---|---|
| Coste | salida 0.20–0.60 USD/M vs 10–40 del principal |
| Latencia | modelos sin razonamiento largo |
| Contexto | pregunta lateral fuera del hilo principal (`/btw`) o en sesión hija (`/aux`) |
| Reutilización | el mismo Flash sirve de gatekeeper de riesgo (nota "Jev" del ToDo) |

---

## 2 · Estado real verificado al cerrar

| Componente | Estado | Verificado cómo |
|---|---|---|
| Catálogo de precios/IDs OpenCode Go | ✅ | `opencode models` (26 modelos) → tabla §7.2 de `recursos/opencode_setup_reference.md` |
| Nombre del comando nativo de consulta lateral | ✅ | doc V2 `/v2/docs/cli/tui`: **`/btw`**, no `/ask` |
| Sintaxis de comando con `model`/`agent`/`subagent` | ✅ | `/v2/docs/commands` (frontmatter + sección Background) |
| `opencode.jsonc` válido | ✅ | `opencode debug config` → exit 0 (`config OK`) |
| Doc canónico §7 nueva | ✅ | `ls -la recursos/opencode_setup_reference.md` → 15.655 B; secciones `## 0`…`## 7` + `## Tags` |
| Residuo captura → canónico | ✅ | `.claude/scripts/verificar_residuo.sh` → `perdida == 0` (4 tokens duros, 1 🔵 reubicado) |
| Archivo `~/.config/opencode/commands/aux.md` | 🟡 | creado, 349 B; **no** confirmado en TUI |
| Recarga en caliente de config | 🔴 | log: `inotify_add_watch on '/home/eldaniels/.config/opencode' failed: Not a directory` |

**Lo que NO quedó resuelto:**

- `/aux` nunca se ejecutó: no hay evidencia de que el comando se descubra ni de que responda.
- Benchmark de 10 preguntas: no ejecutado → el modelo de `/aux` es **hipótesis**, no medición.
- Drift V2 en `opencode.jsonc` (`scout` sin `mode` → agente *primary* vacío) documentado, no corregido.
- La nota Jev sigue sin decidir (referencia / hook / subagente).

---

## 3 · Archivos tocados — con ruta verificada

| Ruta | Acción | Qué cambió y por qué |
|---|---|---|
| `recursos/opencode_setup_reference.md` | modificado | §7 nueva (3 niveles, catálogo verificado, correcciones, `/aux`, benchmark, palanca de esfuerzo) + drift V2 anotado en §6 + encabezado "Actualizado 2026-11-22" |
| `inbox/22-11-26_captura_modelo-auxiliar-opencode.md` | creado | captura fuente con precios restaurados (zsh había expandido `$0.14`) |
| `_index.md` | modificado | fila de la captura (archivado, fusión §7) + fila de `recursos/opencode_setup_reference.md` con §7 |
| `ToDo_global_eldaniels.md` | modificado | bloque "MODELO AUXILIAR PERMANENTE — /aux" + corrección de la nota Jev ("Haiku 5.5 Flash V4.1" no existe) |
| `inbox/22-11-26_handoff_modelo-auxiliar-opencode.md` | creado | este archivo |

**Cambios fuera del repo:**

- `~/.config/opencode/commands/aux.md` → `.agents/opencode/config/commands/aux.md` (gitignored).
  Contenido literal en §8; es lo único que hay que recrear para restaurar `/aux`.

---

## 4 · Evaluado y descartado

| Opción / intento | Veredicto | Razón |
|---|---|---|
| `/ask` como comando nativo | ❌ descartado | no existe en V2; el real es `/btw` |
| `/btw` como auxiliar permanente | 🔶 evaluado | usa el **modelo de sesión**; no permite modelo barato |
| Comando con `model:` sin `agent` | ❌ descartado | el override de modelo puede quedarse pegado a la sesión principal |
| Comando con `agent: plan` + `subagent: true` | ✅ adoptado | sesión hija, solo lectura, padre conserva agente y modelo (`/v2/docs/commands#background`) |
| `muse-spark-1.3-contributor` como default | 🔶 evaluado | salida más barata (0.10/0.20) pero sin SLA: candidato a benchmark, no dependencia |
| Variantes gratis (`hy4-flash-free`, `beam-free`, `iceman-contributor-free`) | 🔶 evaluado | 0/0, sirven para probar; sin garantía de estabilidad |
| Elegir Flash "para bajar el consumo eléctrico" | ❌ descartado | corre remoto: baja coste del proveedor y latencia, no electricidad de fibonacci |

**Suposiciones que resultaron falsas:**

- "El texto de origen traía precios fiables" → llegaron corruptos: zsh expandió `$0.14` a
  `/usr/bin/zsh.14`.
- "DeepSeek V4.1 Flash cobra según horario (0.15–0.30 / 0.60–1.20)" → no aparece en el catálogo.
- "Salida más barata = modelo más rápido/mejor" → sin medir, es publicidad.
- "Editar el comando se recarga solo" → el servidor no puede vigilar el symlink de config.

---

## 5 · Decisiones tomadas

- [x] El auxiliar va por **comando propio**, no por `/btw`, *porque* `/btw` no permite cambiar de
      modelo.
- [x] `agent: plan` + `subagent: true`, *porque* impide que un Flash toque el repo y evita que el
      modelo override contamine la sesión principal.
- [x] Modelo inicial `opencode-go/mimo-v2.6-flash` (0.14/0.28, caché 0.0028), *porque* es el
      equilibrio más barato entre entrada y salida y no declara variantes que suban el gasto.
      **Provisional hasta el benchmark.**
- [x] Default de esfuerzo = la variante más baja que responda bien, *porque* un Flash con `#max`
      gasta más razonamiento que un Haiku con `#none`.
- [ ] Decisión abierta — modelo definitivo de `/aux`: falta el benchmark §7.5.
- [ ] Decisión abierta — qué hacer con `scout` en `opencode.jsonc`: falta decidir entre borrarlo o
      definirlo `subagent` con `mode`.

**Punto ciego `[!]`:** se adoptó la recomendación del texto de origen ("MiMo primero") con
evidencia de tarifa, no de calidad — exactamente el patrón de diseñar antes de medir.

---

## 6 · Siguientes pasos

1. [ ] Abrir la TUI y ejecutar `/aux ¿qué hace git rebase --onto?`. Si el comando no aparece:
       `/reload`; si sigue sin aparecer, reiniciar con `opencode service restart`.
2. [ ] Correr el benchmark §7.5: 10 preguntas reales × `mimo-v2.6-flash`, `qwen3.8-flash`,
       `glm-5.3-flash`, `claude-haiku-5-5`, `muse-spark-1.3-contributor`. Medir latencia, tokens
       in/out (plugin `usage.tsx`), repreguntas y calidad.
3. [ ] Fijar el modelo de `/aux` con los datos (una línea en `commands/aux.md` + §7.4 del doc).
4. [ ] Resolver el drift de `scout` y anotar que V2 no lo trae.
5. [ ] Decidir la nota Jev ¿reutiliza el mismo Flash? (un modelo, dos usos).

**Bloqueadores:** ninguno técnico. El paso 1 depende de abrir la TUI (no hay endpoint para listar
comandos: `GET /api/command` devuelve `data: []`).

**Riesgo mayor:** que el `model:` del comando no resuelva por ID de provider (`opencode-go`) y falle
en silencio o caiga al modelo de sesión. Probarlo **antes** de invertir en el benchmark.

---

## 7 · Regla de oro para quien retome esto

1. No elijas el auxiliar por tarifa: el benchmark de 10 preguntas es el único árbitro.
2. `Diseñado ≠ medido`: el comando existe en disco, pero nadie lo ha visto responder.
3. Revisa la caché de lectura antes que el precio de salida — el auxiliar ve el contexto.

---

## 8 · Datos duros a preservar

```
# ~/.config/opencode/commands/aux.md   (gitignored)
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

Catálogo OpenCode Go, 2026-11-22, USD/M tokens (entrada/salida/caché-lectura):

```
muse-spark-1.3-contributor   0.10 / 0.20 / 0.002   variants minimal..xhigh
claude-haiku-5-5             0.10 / 0.50 / 0.010   none..max  (0.50/2.50 >100K)
gpt-6-luna                   0.10 / 0.50 / 0.010   none..max  (0.20/0.75 >272K)
mimo-v2.6-flash              0.14 / 0.28 / 0.0028  sin variantes
qwen3.8-flash                0.15 / 0.47 / 0.016   none/low/medium/xhigh
glm-5.3-flash                0.15 / 0.50 / 0.030   low/high/max
deepseek-v4.1-flash          0.15 / 0.60 / 0.003   low/high/max   (opencode: 0.12/0.48)
minimax-m3.1-flash           0.15 / 0.60 / 0.015   low..max
gratis opencode-go: hy4-flash-free · iceman-contributor-free · beam-free   (0/0)
local ollama: qwen2.5-coder:1.5b · deepseek-coder:6.7b
```

Comandos y salidas clave:

```
opencode --version                      → opencode v2.2.5
opencode debug config                   → config OK (exit 0)
opencode api get /api/command           → {"location":{"directory":"/home/eldaniels"},"data":[]}
log: inotify_add_watch on '/home/eldaniels/.config/opencode' failed: Not a directory
~/.config/opencode → ~/Codes/mi-criterio/.agents/opencode/config   (symlink)
verificar_residuo.sh inbox/22-11-26_captura_modelo-auxiliar-opencode.md \
  recursos/opencode_setup_reference.md  → 4 duros · 3 presentes · 🔴 0 · 🔵 1
```

Commits de la sesión:

```
c7389c6 docs(P2): modelo auxiliar /aux + catálogo OpenCode Go verificado
f48bdec inbox(add): 22-11-26 captura modelo auxiliar opencode
```

---

## 9 · Destino sugerido

**Doc canónico:** ya fusionado — `recursos/opencode_setup_reference.md` §7. No crear doc nuevo.
**Actualiza `perfil_maestro`:** no (§7 es configuración de herramienta, no identidad ni stack
profesional).
**Código a extraer:** no aplica; `commands/aux.md` es configuración, vive gitignored y se recrea
desde §8.
**Insight cross-lens:** el mismo criterio de "medir antes de construir" que el repo aplica a
finanzas y energía aplica a elegir modelos: una tarifa no es un benchmark, igual que un precio de
laptop no es una decisión de compra.
