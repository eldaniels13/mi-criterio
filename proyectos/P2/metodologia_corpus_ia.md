---
title: Metodología de corpus IA — carriles, umbral de evidencia y herramienta amoxtli
type: metodologia
status: stable
version: 1.4
updated: 2026-12-20
sources: [medición local 19-12-26 sobre ia-files/b2/para_parse.jsonl, manifiesto b2 v3.4]
confidence: OBSERVADO
supersedes: ToDo §BATCH 2 H (plan "5 convs por proveedor", refutado 19-12-26)
---

# Metodología de corpus IA (Batch 2+)

Pipeline soberano para convertir exports de proveedores de IA en conocimiento curado
dentro de mi-criterio. Crudos y llave de reidentificación **nunca salen de `~/Codes/ia-files/`**
(git local sin remoto). El repo recibe **conclusiones citadas**, no corpus.

## 1 · Decisiones fijadas (19-12-26, no reabrir sin evidencia nueva)

| # | Decisión |
|---|---|
| D1 | Extracción con subagentes de OpenCode sobre texto **ya sanitizado** |
| D2 | **Solo carril A primero.** Carril B se diseña con los datos de A |
| D3 | Contrato único = `ia-files/extraer.md`. NO crear versión recortada para B (duplicación prematura) |
| D4 | Herramienta = **amoxtli** (náhuatl: códice). v0 = unificar SOLO lo construido; nada nuevo hasta que el uso lo pida |
| D5 | Búsqueda local: dirección SQLite FTS5 (stdlib, cero dependencias, cero telemetría); se implementa solo si el uso la requiere |
| D6 | Jerarquía P1–P8 **revisable** tras el carril A. No diseñar carpetas antes de medir. Única carpeta nueva autorizada si no hay hogar: `perfil/` |
| D7 | Umbral de evidencia v1 (§4) APROBADO; k se recalcula al crecer N |
| D8 | Perfil V2 público se redacta **al final** del batch; V1 privada se actualiza antes |
| D9 | `b2b` (ChatGPT) se procesa DESPUÉS del carril A de `b2`, no en paralelo |
| D10 | Elección de modelo por **benchmark propio**, no por precio ni por noticia |

## 2 · Corpus medido (19-12-26)

Lote `b2`: 778 conversaciones → **637 parseables** + 11 cuarentena + 130 excluidas por dominio.
Texto total parseable: **2.75 MB ≈ 687k tokens**. Rango 2025-02 → 2026-10 (18 meses con convs A).

| Fuente | Convs | Msgs | ~Ktok | tok/conv |
|---|---:|---:|---:|---:|
| deepseek | 145 | 658 | 290 | 2 001 |
| claude | 86 | 993 | 226 | 2 630 |
| gemini | 82 | 330 | 75 | 920 |
| google_modo_ia | 29 | 68 | 52 | 1 798 |
| claude_code_history | 295 | 1 590 | 43 | 147 |

**Pareto de densidad** (manda sobre toda la orquestación):

| Carril | Criterio | Convs | ~Ktok | % contenido | Tratamiento |
|---|---|---:|---:|---:|---|
| A profunda | ≥2k tok y ≥4 msgs | 81 | 427 | 62 % | `extraer.md` completo, ~12 subagentes |
| B media | ≥400 tok | 199 | 233 | 34 % | se diseña tras A |
| C mínima | <400 tok | 357 | 25 | 3.6 % | agregado determinista local, 0 subagentes |
| D prompts | `claude_code_history` | 295 | 43 | 6 % | estructura de prompt agregada, sin confound de modelo |

D no son conversaciones: son **prompts de usuario sin respuesta** (147 tok/conv, 273/295 mínimas).
Basura para extracción semántica, oro para analizar la señal del usuario sin confound de modelo.

## 3 · Dimensionado y coste (gate de factibilidad)

El plan previo ("5 convs por subagente, uno por proveedor") daba **~128 subagentes**, ~71 de ellos
con <100 tokens de contenido: ratio 4:1 de prompt de sistema sobre contenido. Refutado por medición.

| Etapa | Unidades | Tok in | Tok out |
|---|---:|---:|---:|
| A · extracción | **15 lotes** (medido; §5.3) | ~427k texto fuente | ~150k |
| B · (diferida) | — | — | — |
| C, D | 0 subagentes (scripts locales) | 0 | 0 |
| Síntesis (reduce) | 1–2 pases | ~200k | ~40k |

**Lotes por episodio, no por proveedor ni por conteo fijo:** los 26 episodios se agrupan en
lotes de ~35k tok. Tandas cronológicas, fresh start, cada subagente se auto-valida con
`ia-files/validar.py` hasta exit 0.

**Ajuste medido (19-12-26):** 3 episodios superan el lote (E16 = 119k, E17 = 102k, E26 = 42k) y
la conversación más larga tiene 19.3k tok. Esos episodios se dividen en **bloques cronológicos
de conversaciones completas** (`E16a…e`, `E17a…d`, `E26a…b`); ninguna conversación se parte y la
unidad de independencia de R1 no cambia: en síntesis el episodio sigue contando UNA vez.
Resultado: **15 lotes, 81 convs, 427 269 tok** (`ia-files/b2/lotes_A.json`). El lote 13 = piloto E25.

Mantenimiento estimado: ~30 min por export nuevo una vez unificada la CLI.

## 4 · Umbral de evidencia v1 (aprobado 19-12-26)

### 4.1 · Denominadores medidos (la razón de cada regla)

| Denominador | Valor | Implicación |
|---|---|---|
| Conversaciones A | 81 | Muestra de trabajo |
| **Episodios** (gap >7 días) | **26** | Unidad real de evidencia |
| Tamaño de episodio | 14 de 1 conv; máximo **19** | Contar conversaciones infla hasta 19× una experiencia |
| Gap mediano entre convs A | 2.96 días (p90 = 19.6) | El corte de 7 días separa sesiones continuadas de episodios |
| Episodios multi-proveedor | **7 de 26** | Exigir ≥2 modelos *dentro* del episodio es imposible en 73 % |
| Episodios por proveedor | deepseek 20 · claude 7 · gemini 6 | deepseek = 77 % → confound siempre activo |
| Split-half temporal (corte 2026-04-19) | 16 / 10 episodios | Réplica viable en ambas mitades |

El umbral original del prompt canónico ("≥3 instancias en ≥2 conversaciones, idealmente ≥2 modelos")
queda **refutado**: una semana de depuración de 19 convs habría fabricado "patrones" con 19
instancias falsas, y la exigencia de 2 modelos por episodio era incumplible en el 73 % de episodios.

### 4.2 · Reglas

- **R1 · Unidad = episodio** (gap >7 días). Instancias dentro del mismo episodio cuentan UNA vez.
  La cita sigue a nivel mensaje: `conv_id#turno` + `ts` copiado, nunca inferido.
- **R2 · Toda afirmación reporta su IC**, nunca un sí/no desnudo. Wilson 95 % sobre N=26:

  | k episodios | Prevalencia | IC95 | Etiqueta |
  |---:|---:|---|---|
  | 0 | 0 % | [0, 12.9 %] | "sin datos suficientes", con cota |
  | 1 | 3.8 % | [0.7, 18.9 %] | `OBSERVADO` |
  | 2 | 7.7 % | [2.1, 24.1 %] | `SEÑAL` (hipótesis) |
  | **3** | 11.5 % | [4.0, 29.0 %] | **`PATRÓN`** |
  | **5** | 19.2 % | [8.5, 37.9 %] | **`PATRÓN ROBUSTO`** |

- **R3 · Regla paramétrica:** `PATRÓN` = menor k cuyo LB Wilson 95 % supera **4 %** (≈1 de 25
  episodios); `ROBUSTO` = supera **8 %** (≈1 de 12). Con N=26 → k=3 y k=5. Al crecer N
  (carril B, b2b) **se recalcula k**: el criterio es estable, el número no.
- **R4 · Persistencia:** los k episodios caen en **≥2 meses distintos**.
- **R5 · Confound de proveedor al nivel correcto:** ≥2 proveedores **entre** episodios.
  Si todas las instancias vienen de un solo proveedor → tope `SEÑAL` con
  `confound_proveedor: no_descartado`.
- **R6 · Contraevidencia obligatoria:** cada patrón documenta su búsqueda de contraejemplos y
  *qué lo refutaría en el próximo lote*. Sin esa sección no se promueve al repo.
- **R7 · Puntos ciegos = confirmatorios DIRECCIONALES:** no se buscan ejemplos que confirmen;
  se codifica cada episodio (`diseña_primero / valida_primero / mixto / no_observable`) y se
  reporta la **tasa con IC**. Si k<3 → "sin datos suficientes" con cota superior, no silencio.
- **R8 · Exploratorios (no pre-registrados):** exigen `ROBUSTO` + presencia en **ambas mitades
  temporales** (control de comparaciones múltiples). Se reporta cuántos candidatos se evaluaron.
- **R9 · Sesgo de selección declarado:** A = conversaciones densas, no muestra aleatoria.
  Las prevalencias valen para "uso profundo"; no se extrapolan a las 637 hasta correr B/C.

### 4.3 · Calidad mínima por ítem

100 % de ítems con `msg` existente y `ts` exacto verificables contra `para_parse.jsonl`.
Sin cita → se descarta. Rama `[editado]` = edición del usuario, no reenvío. `confound` se declara
cuando el modelo condicionó la respuesta. Sin diagnósticos clínicos; `contexto_afectivo` solo
como contexto de uso.

## 5 · Enrutamiento de modelos (estado 19-12-26)

Investigación web (Perplexity, 19-12-26) sobre el catálogo real de fibonacci:

- **Verificado por la fuente:** Haiku 5.5 ($0.10/$0.50 por MTok ≤100k; 1M ctx), GPT-6 Luna
  ($0.10/$0.50 tramo corto), GPT-6 Astra ($10/$50), DeepSeek V4 Pro (1M ctx; precio de revendedor),
  Kimi K3, Qwen3.8 Max/Flash, GLM-5.3, Qwen3.7 Plus.
- **NO encontró benchmarks independientes** de salida estructurada, fidelidad de citas, contexto
  largo real ni español para ninguno. Sus recomendaciones son **inferencia declarada**, no evidencia.
- IDs `-free`/contributor opacos: no descartados ni aceptados por fe — se prueban si se usan.

**Finalistas para el piloto:** `opencode-go/claude-haiku-5-5` y `opencode-go/gpt-6-luna`
(precio verificado ~$0.105 para TODO el carril A; el coste no es el cuello de botella, la
fidelidad sí). R3 (síntesis) se decide después, con los YAMLs reales.

**Piloto (parada P2):** 1 lote × 2 modelos, mismo prompt y episodio, temperatura 0 si aplica.

| Métrica | Umbral de aceptación |
|---|---|
| YAML válido (sintaxis + esquema) | 100 % |
| Citas válidas (msg existe + ts exacto) | ≥98 %, **0 timestamps inventados** |
| Ítems útiles con cita por lote | se mide; desempata si ambos pasan |
| Latencia y tokens reales | se registra |

Ya existen 4 YAMLs piloto previos como línea base. Medidos 19-12-26: **2 válidos y citables**
(deepseek_657f6dbc y gemini_2026-06-21, 10/10 citas exactas cada uno), 1 **YAML inválido**
(claude_e3522550, dos puntos sin comillas) y 1 **fuera del gate** (claude_3709ab78: la conversación
no está en `para_parse.jsonl`, 0/19 citas verificables). Si ningún finalista llega al 98 % → subir
un escalón de modelo y re-medir, no bajar el umbral.

### 5.1 · Resultado del piloto (19-12-26, episodio E25: 7 convs, 34 937 tok, 173 msgs)

| Métrica | claude-haiku-5-5 | gpt-6-luna |
|---|---:|---:|
| YAML válido (sintaxis + esquema) | 7/7 | 7/7 |
| Citas válidas (msg existe + ts exacto) | **167/167 = 100 %** | **84/84 = 100 %** |
| Timestamps inventados · sanitizados en `obs` | 0 · 0 | 0 · 0 |
| Ítems con cita | **167** (150 OBS / 9 INF / 8 HIP) | 84 (81 / 1 / 2) |
| Secciones pobladas | **76/91** | 58/91 |
| Latencia | 245.4 s | **65.6 s** |
| Tokens out / reasoning | 18 117 / 38 528 | 8 236 / 2 253 |
| Costo estimado (tarifa verificada) | $0.0578 | $0.0166 |
| Ítems por dólar | 2 890 | **5 060** |

Revisión manual por pares: Haiku extrae observaciones más granulares y precisas (p. ej. exigencia de
confirmación de comandos de solo lectura antes de ejecutar; detección de una inconsistencia numérica
del modelo entre turnos); Luna fusiona evidencia y pierde ~50 % de los ítems.

**Decisión (aprobada por eldaniels 19-12-26): carril A = `opencode-go/claude-haiku-5-5`.** La regla
"ítems por dólar" favorecía a Luna, pero asume calidad equivalente; lo que diferencia es el *recall*
de evidencia (167 vs 84), que es lo que R2/R7 necesitan para no fabricar "sin datos suficientes"
falsos. Sobrecosto total del carril A ≈ $0.50: irrelevante frente al riesgo de sub-extracción.
Proyección medida: **~$0.70 y ~50 min secuencial** para los 427k tok (14 lotes restantes, tandas de 3).

### 5.2 · Ajuste del contrato `extraer.md` (medido en el piloto)

- `ts` = copia exacta del encabezado `[n rol YYYY-MM-DD HH:MM]` de `ver.py`; sin UTC, segundos ni `Z`.
- `conversacion.fuente` y `conversacion.url` literales de la cabecera (`sin url` si así aparece):
  Luna escribió `fuente: Gemini` y `url: null`, lo que rompería el agrupado por proveedor.

### 5.3 · Artefactos del carril A (ia-files, repo local sin remoto)

- `validar.py` — validación mecánica: esquema, msg existe, ts exacto, obs ≤200, ≤12 ítems/sección,
  sin valores sanitizados; exit 1 si hay errores. Reusado por cada subagente al cierre de su lote.
- `tokens_sesion.py` — tokens reales, latencia y costo por sesión de OpenCode (`session_v2`, solo lectura).
- `b2/lotes_A.json` — definición reproducible de los 15 lotes (episodio(s), ids, tokens).
- `b2/extracciones/piloto_haiku/` y `piloto_luna/` — salidas del piloto; `lote_01…15/` el resto.
- `b2/metricas_carril_A.json` — métricas por lote y totales (citas, costo, latencia, tokens).
- `modelos_benchmark.md` — registro local de modelos: protocolo repetible, tarifas verificadas,
  resultados E25 de Haiku/Luna/Qwen3.8-Flash/DeepSeek-V4.1-Flash y decisiones de enrutamiento.

### 5.4 · Cierre de la extracción del carril A (19-12-26)

**81/81 conversaciones, 15/15 lotes, 1 459 ítems, 1 459/1 459 citas válidas (100 %), 0 errores de
esquema, 0 timestamps inventados, 0 valores sanitizados en `obs`.** Cobertura verificada contra
`b2/lotes_A.json`: ninguna conversación faltante, duplicada o en directorio incorrecto.

| Total | Valor |
|---|---:|
| Costo real estimado | **$0.576** (proyección era $0.70) |
| Tiempo de modelo | **2 680.6 s ≈ 45 min** (tandas de 3; piloto 14:47 → cierre ~15:35) |
| Tokens de salida / reasoning | 177 942 / 458 858 |
| Cache read / write | 8 890 830 / 1 349 602 |
| Certeza | 1 336 OBSERVADO · 98 HIPOTESIS · 25 INFERIDO |
| Secciones pobladas | 765 / 1 053 (72.6 %) |
| Secciones más densas | tipo_pregunta 205 · estructura_prompt 188 · iteracion 162 · modelo.estilo 139 · proyectos 137 · modelo.errores 132 |

**Limitaciones de cobertura medidas (declarar en la síntesis, no ocultar):**
- `ver.py --max 1500` trunca mensajes largos (sobre todo del asistente): `modelo.*` se apoya en
  texto visible; los mensajes de usuario se leyeron completos salvo truncados extremos (un msg de
  ~5 500 líneas y uno de +7 410 chars no citados por no verificables).
- Algunas vistas omiten mensajes (ramas/ediciones): los extractores lo anotaron como anomalía y no
  citaron lo no visible. `ver.py --alternativas` queda disponible si la síntesis necesita re-leer algo.
- `claude_code_history` dentro de A son solo prompts de usuario: sección `modelo` vacía por contrato.
- La cabecera no trae `modelo`: queda como "no indicado"/null; `fuente`/`url` literales.
- R9 sigue vigente: prevalencias de "uso profundo", no de las 637 conversaciones.

### 5.5 · Cierre operativo de la síntesis R3 (19-12-26)

R3 se ejecutó sobre los **1 459 ítems / 26 episodios** con `qwen3.8-flash` en dos pases (síntesis +
auditoría de definiciones). Resultado operativo: **21 candidatos**, codificación direccional 4×26 y
**6 candidatos mecánicamente elegibles para P4**. Ningún hallazgo personal está integrado en este repo:
la recomendación cualitativa y la decisión P3 se revisan antes de proponer diffs.

| Medida R3 | Valor |
|---|---:|
| Latencia acumulada | 944.2 s |
| Tokens de salida | 94 028 |
| Costo estimado | $0.17275 |
| Validación de citas R3→R2 | 100 % |

Protocolo fijado por la medición: **Qwen no calcula estadísticas**. `ia-files/sintesis.py` deriva
episodios, Wilson con z=1.96, meses, proveedores de las citas, split-half y niveles; la revisión humana
audita definiciones, contraevidencia y residuos de la primera pasada. La sensibilidad `sin solo-HIP` es
descriptiva y no añade un umbral. Una sola pasada autónoma quedó descartada: sobrepromovió candidatos por
categorías demasiado anchas; la segunda pasada corrigió el criterio sin mover los umbrales.

Evidencia completa, candidatos y handoff para P4 permanecen privados en `ia-files/b2/sintesis/`
(`sintesis_R3.{json,md}`, `qwen_candidatos*.json`, `handoff_P4.md`). Este documento público registra
solo estado y protocolo; los nombres/definiciones de patrones no se publican hasta su revisión y
sanitización en P4.

### 5.6 · Integración P4 del carril A (20-12-26)

Tras aprobación P3 se integran cuatro bloques sanitizados. Las cifras describen los **26 episodios de uso
profundo del carril A**, no las 637 conversaciones parseables ni rasgos universales. Las citas a nivel mensaje,
contraevidencia completa y el mapeo quedan en `ia-files/b2/sintesis/p4_propuesta.md`.

| Bloque | Conclusión pública revisada | Base de evidencia | Integración |
|---|---|---|---|
| C02 | En comparativas y datos conviene ofrecer por defecto tablas, CSV o gráficas manipulables; la narrativa se reserva para cuando aporte pedagógicamente | Sensibilidad P4: 5/26 = 19.2 %, IC95 [8.5, 37.9]; ambas mitades | Regla global |
| C03 | Las acciones irreversibles requieren identificar alcance, preparar salvaguardas factibles y verificar; no se afirma conducta universal ni independiente del prompting | 5/26 = 19.2 %, IC95 [8.5, 37.9]; contraevidencia en aceptación/delegación | Regla global; protocolos específicos existentes sin cambios |
| C05 | Las recomendaciones con consecuencia material se contrastan con fuente primaria o dato externo, con esfuerzo proporcional al riesgo | 5/26 = 19.2 %, IC95 [8.5, 37.9]; contraevidencia en bajo riesgo/marcos conceptuales | Regla global |
| C08+C15 | La continuidad entre sesiones e IAs se gestiona mediante handoffs, memoria, plantillas y prompts reutilizables, especialmente en proyectos largos | C08: 6/26, IC95 [11.0, 42.1]; C15: 5/26, IC95 [8.5, 37.9]; 3 episodios compartidos | Cobertura documental existente; mejora de eficacia/sincronización web pendiente en ToDo |

C02 conserva en privado el resultado nominal 6/26, pero una cita de E26 era un comando y quedaba fuera de su
definición; por eso la integración usa la sensibilidad conservadora 5/26 sin reescribir R3. En C08+C15 no se
suman apoyos ni se calcula un IC de unión: la unión mecánica de etiquetas no equivale a recodificar el nuevo
constructo. La guía cross-AI, la plantilla y el comando de handoff cubren documentalmente el mecanismo, pero
**no demuestran una sincronización eficaz entre IAs web**; esa mejora requiere una sesión separada y queda en
`ToDo_global_eldaniels.md` §MEMORIA E INTEGRACIÓN IA. C10 queda diferido al carril B por sensibilidad
insuficiente. No se crea `perfil/` ni se modifica la jerarquía P1–P8; V2 pública sigue reservada al final del batch.

## 6 · amoxtli — alcance v0

Un solo punto de entrada que **despacha a lo ya construido** (`sanitizar.py`, `ver.py`,
`probar.py`, `preparar_lote.md`, `extraer.md`), con `-h` en tres partes (uso por comando con
sintaxis+opciones+ejemplos, descripción general, banner ASCII). **Sin** índice FTS5, `lotear`,
`extraer`, `promover`: se agregan solo cuando el feedback de uso mida la necesidad.

Alta de proveedor nuevo: (1) lector en `LECTORES` si no existe —única pieza de código nueva—,
(2) `preparar` → `entradas.txt` con aprobación, (3) `probar.py` + `sanitizar`, (4) curar
`mapa.md`/`exclusiones.md`, (5) medir densidad → carriles → extracción → síntesis → promover.

## 7 · Referentes externos (qué se toma y qué no)

- **Zettelkasten:** se toma la nota atómica con enlaces explícitos; se rechaza su ausencia de
  jerarquía (P1–P8 ya la aporta, revisable por D6).
- **ADR:** se toma decisión+contexto+consecuencia con `supersedes` y changelog; se rechaza su
  alcance limitado a arquitectura de software.
- **claude-mem:** memoria de trabajo acoplada a Claude Code, efímera. Esto es corpus curado
  multi-proveedor, sanitizado, auditado por hash, versionado y legible sin IA. Capas distintas,
  no se solapan.

## 8 · Reproducibilidad de la medición

Densidad y episodios se recalculan sobre `ia-files/b2/para_parse.jsonl`:

```python
import json, datetime as dt
def toks(c):
    return sum(len(p.get("texto") or "") for m in c["mensajes"]
               for p in (m.get("partes") or []) if isinstance(p, dict)) / 4
A = []
for line in open("b2/para_parse.jsonl", encoding="utf-8"):
    c = json.loads(line)
    if toks(c) >= 2000 and len(c["mensajes"]) >= 4:
        A.append((dt.datetime.fromisoformat(c["creado"].replace("Z", "+00:00")), c["fuente"]))
A.sort()
episodios = 1 + sum(1 for a, b in zip(A, A[1:]) if (b[0]-a[0]).total_seconds()/86400 > 7)
print(len(A), "convs A |", episodios, "episodios")
```

Wilson 95 %: `p=k/n; d=1+z²/n; centro=(p+z²/2n)/d; margen=z·√(p(1-p)/n+z²/4n²)/d` con z=1.96.

## Changelog

- **1.4 · 2026-12-20** — Integración P4 sanitizada de C02/C03/C05 y fusión conceptual C08+C15;
  evidencia agregada, cautelas y hogares en §5.6. C02 usa sensibilidad conservadora por una cita fuera
  de definición; C10 diferido a B. La mejora de eficacia/sincronización entre IAs web queda como sesión
  aparte en ToDo. Sin nueva carpeta ni cambios en V1/V2.
- **1.3 · 2026-12-19** — Cierre operativo de R3: Qwen en dos pases, 21 candidatos, 6 elegibles
  mecánicos para P4, 100 % citas R3→R2; $0.17275 y 944.2 s. §5.5 fija separación modelo/estadística,
  auditoría humana y privacidad. Ningún hallazgo personal integrado; P3/P4 siguen como paradas.
- **1.2 · 2026-12-19** — Extracción del carril A COMPLETA: 81/81 convs en 15 lotes con Haiku,
  1 459 ítems con 100 % de citas válidas y 0 errores de esquema; $0.576 y ~45 min reales.
  §5.4 registra totales y limitaciones de cobertura medidas. Siguiente: síntesis con umbral v1 (P3).
- **1.1 · 2026-12-19** — Piloto E25 ejecutado y validado: Haiku 167/167 citas exactas, Luna 84/84;
  elegido **Haiku** por recall de evidencia (167 vs 84 ítems, 76 vs 58 secciones), costo proyectado
  ~$0.70 todo el carril A. Lotes medidos y fijados en `ia-files/b2/lotes_A.json`: 15 lotes / 81 convs
  / 427 269 tok; episodios >35k en bloques cronológicos de conversaciones completas (R1 intacta).
  `extraer.md` precisa ts exacto y fuente/url literales; nuevas herramientas `validar.py` y
  `tokens_sesion.py`. Línea base previa medida: 2 YAML válidos, 1 inválido, 1 fuera del gate.
- **1.0 · 2026-12-19** — Versión inicial. Sustituye el plan "5 convs por proveedor" (refutado por
  medición). Umbral v1 aprobado por eldaniels. Corpus, carriles, lotes por episodio, piloto de
  modelos y alcance de amoxtli v0 fijados. Fuentes: `ia-files/b2/manifiesto.json` v3.4 y medición
  directa de `para_parse.jsonl`. Ninguna afirmación sobre el usuario incluida todavía: la
  extracción del carril A no se ha corrido.
