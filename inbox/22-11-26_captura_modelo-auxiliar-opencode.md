# 22-11-26 — Modelo auxiliar permanente estilo Haiku para OpenCode CLI

**Lente(s):** P2 (× P8 · coste/energía)

## Qué

Respuesta de un modelo externo (pegada dos veces en la misma sesión, idéntica) proponiendo un
**modelo auxiliar de baja latencia/coste** dentro del flujo de OpenCode: niveles micro/ligero/
principal, lista de candidatos del catálogo OpenCode Go con precios, `/ask` como comando nativo
para preguntas laterales, comando personalizado con modelo fijo, y un benchmark de 10 preguntas.

**Defecto de la fuente:** los precios llegaron corruptos porque zsh expandió `$0.14` como si fuera
la variable `$0` → `/usr/bin/zsh.14`. Aquí se restauran a `$0.14`; el resto del texto va tal cual.

## Por qué me sirve

Es la formulación explícita de una regla que ya rondaba el ToDo (gatekeeper "Jev"): **el modelo
principal no debe gastar contexto en lo que un Flash resuelve**. Aporta catálogo, comando y
protocolo de medición. Verificado y destilado en
`recursos/opencode_setup_reference.md` §7.

## Fuente

Respuesta de IA web, sin URL ni autor citados; catálogo OpenCode Go. Precios e IDs re-verificados
contra `opencode models` el 2026-11-22.

---

## Texto recibido (precios restaurados)

Integrar un modelo de la categoría de Claude Haiku como modelo auxiliar permanente dentro del flujo
de OpenCode CLI. No es un modelo barato sin más; la filosofía es:

- Baja latencia: responde rápido, sin razonamientos prolongados.
- Bajo consumo de tokens: instrucciones y respuestas concisas.
- Bajo coste computacional: modelos pequeños u optimizados.
- Suficiente inteligencia para tareas cotidianas: preguntas técnicas sencillas, explicaciones,
  consultas sobre código, pequeñas decisiones.
- No usar razonamiento profundo cuando no hace falta.

Distinción importante: tokens ≠ energía. Un modelo puede generar pocos tokens y usar mucha
computación interna. Hay que considerar tamaño, arquitectura, latencia, razonamiento y coste.

### 1 · Tres niveles

| Nivel | Función | Comportamiento |
|---|---|---|
| Micro | consultas rápidas | respuestas sencillas, poco razonamiento |
| Ligero | asistente cotidiano | buena comprensión y capacidad técnica |
| Principal | trabajo complejo | programación, arquitectura, razonamiento |

"No necesitas usar tu modelo principal para preguntar qué significa una función de Python, cómo
funciona un comando de Bash o qué hace un parámetro de Git."

### 2 · Candidatos en OpenCode Go (tarifas de referencia $/millón, no consumo eléctrico)

Selección inicial, en orden:

1. **MiMo-V2.6-Flash** — entrada $0.14 / salida $0.28. Primera prueba: preguntas sencillas,
   explicaciones técnicas, consultas rápidas. "Me parece interesante por su bajo coste de
   generación."
2. **Qwen3.8 Flash** — $0.15 / $0.47. Consultas generales, comprensión de instrucciones,
   asistencia técnica ligera.
3. **GLM-5.3-Flash** — $0.15 / $0.50. Programación, interpretación de código, tareas auxiliares.
4. **DeepSeek V4.1 Flash** — $0.15–0.30 / $0.60–1.20, "precio cambia según horario".
5. **Claude Haiku 5.5** — $0.10 / $0.50 hasta 100K de contexto. Referencia original, se conserva
   como punto de comparación.

Recomendación: empezar por MiMo Flash y Qwen Flash. "No asumiría que MiMo es más inteligente o más
rápido por ser más barato: eso hay que comprobarlo con tus tareas reales."
Observación: **Muse Spark 1.3 Contributor** aparece con tarifas aún menores, pero sujeta a regiones
y condiciones promocionales; no tomarla como dependencia principal.

### 3 · ¿Existe en OpenCode CLI?

"Sí, existe nativamente. No necesitas extensiones ni comandos personalizados. OpenCode tiene
exactamente el comando `/ask`" (el nombre del comando no aparece en el texto). Funcionamiento
análogo a Claude Code: envía una pregunta rápida sobre la conversación actual, usa el contexto de
la sesión, ejecuta con el modelo actual, muestra la respuesta en una ventana independiente y **no
incorpora la respuesta a la conversación principal** — "puedes hacer preguntas auxiliares sin
contaminar el historial de trabajo".

Uso: seleccionas el modelo (p. ej. MiMo-V2.6-Flash), luego `/ask`.
**Limitación:** usa el modelo activo de la sesión; no permite elegir otro modelo solo para esa
pregunta. Si el agente principal usa un modelo potente, también lo usará.

### 4 · Un paso más allá

OpenCode permite comandos personalizados con selección de modelo (archivo de comando con
`model`). El identificador del modelo es ilustrativo; hay que sustituirlo por el exacto de
`/models`. Diferencia: el comando propio **sí** introduce la consulta en la conversación; `/ask`
mantiene la respuesta fuera del historial.

### 5 · Arquitectura propuesta

| Nivel | Modelo |
|---|---|
| Consultas incidentales | MiMo Flash |
| Asistente cotidiano | Qwen Flash / GLM Flash |
| Agente principal | Claude / DeepSeek Pro / Kimi |
| Agentes locales | Ollama: privacidad, sanitización, clasificación, tareas repetitivas |

Precisión energética: los modelos de OpenCode Go corren remoto; elegir un Flash no reduce
proporcionalmente la electricidad de la laptop. Sí reduce coste computacional del proveedor y
latencia. Para consumo local: Ollama con un modelo pequeño.

### 6 · Recomendación final

Prueba comparativa entre MiMo Flash, Qwen Flash y Haiku con **las mismas 10 preguntas reales** de
una sesión de programación. Medir: tiempo de respuesta, tokens de entrada y salida, calidad y
precisión, necesidad de repreguntar, consumo de cuota de OpenCode Go. Objetivo: "que tu agente
principal nunca tenga que gastar recursos en tareas que un modelo pequeño puede resolver
satisfactoriamente".

---

<!--
Triage (/process-inbox):
  · El criterio sobrevive completo en recursos/opencode_setup_reference.md §7.
  · Tres afirmaciones del texto quedaron refutadas o corregidas ahí: `/ask` → `/btw`,
    Muse Spark existe, precios por horario de DeepSeek no aparecen en catálogo.
  · Nada accionable se descarta: el benchmark de 10 preguntas va al ToDo.
-->
