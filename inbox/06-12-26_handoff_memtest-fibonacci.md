> **FUSIONADO 06-12-26** → `ToDo_global_eldaniels.md` §CUELGUE DURO +
> `P8_Backup_Wiki/freeze_i915_fsck_incidente.md` §8.
> Resultados del memtest ya registrados (RAM descartada: 5 pasadas, 0 errores,
> 8 h 33 min). El plan con herramientas Windows fue corregido a Arch (`sensors`,
> `stress-ng`, `smartctl`, `upower`); PSR quedó descartado (panel sin soporte).

Actúa como asistente técnico. En esta sesión analizamos fotos de los resultados de Memtest86+ en la laptop "fibonacci" (Dell Latitude 5400, i7-8665U, 32 GB RAM, Arch Linux + COSMIC), que sufre cuelgues duros de plataforma recurrentes. Tu tarea es generar un documento de handoff en español, en Markdown, que yo pegaré en otra sesión (OpenCode sobre el repo mi-criterio).

Reglas:/btwgenera un prompt para que deepseek genere un handoff document sencillo para la sesion donde tomé las fotos de los resultados. ahí tengo un análisis y un plan propuesto que me quiero traer para acá, así que solo genera el prompt para que devuelva el handoff document que te copio y pego en este chat
1. Responde ÚNICAMENTE con el documento. Sin saludo, sin explicación antes ni después, sin envolverlo todo en un bloque de código.
2. Usa esta estructura exacta:
   - Título: `06-12-26_handoff_memtest-fibonacci.md`
   - `## Contexto`: qué se estaba probando y por qué (cuelgues duros; sospechosos: RAM, i915/PSR, firmware/BIOS 1.33.0, EC). Una frase por tema.
   - `## Datos observados en las fotos`: tabla con una fila por foto/pantalla: pasada, test en curso, `Pass`, `Errors`, temperatura si aparece, duración, módulos RAM y velocidad si aparecen, y cualquier línea roja o anomalía. Transcribe los números exactos tal como se ven; si un dato no aparece escribe `no visible`.
   - `## Análisis`: separa explícitamente lo medido de lo interpretado. No inventes nada.
   - `## Plan propuesto`: pasos concretos y ordenados, cada uno con criterio de decisión (si X → Y).
   - `## Preguntas abiertas`: lo que quedó sin responder.
   - `## Evidencia`: lista de fotos y qué muestra cada una.
3. Español, oraciones cortas. No agregues datos, comandos ni conclusiones que no estén en esta sesión.
4. Última línea del documento: `Pegar en: sesión OpenCode de mi-criterio (cuelgue duro fibonacci).`06-12-26_handoff_memtest-fibonacci.md`