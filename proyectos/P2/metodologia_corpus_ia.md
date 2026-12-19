---
title: Metodología de corpus IA — carriles, umbral de evidencia y herramienta amoxtli
type: metodologia
status: stable
version: 1.0
updated: 2026-12-19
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
| A · extracción | ~12 lotes de ~35k tok | ~451k | ~122k |
| B · (diferida) | — | — | — |
| C, D | 0 subagentes (scripts locales) | 0 | 0 |
| Síntesis (reduce) | 1–2 pases | ~200k | ~40k |

**Lotes por episodio, no por proveedor ni por conteo fijo:** los 26 episodios se agrupan en
~12 lotes de ~35k tok **sin partir ningún episodio**, para que cada subagente vea completa la
unidad de independencia. Tandas cronológicas, fresh start.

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

Ya existen 4 YAMLs piloto previos (2 completos con el esquema vigente) como línea base de calidad.
Si ningún finalista llega al 98 % → subir un escalón de modelo y re-medir, no bajar el umbral.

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

- **1.0 · 2026-12-19** — Versión inicial. Sustituye el plan "5 convs por proveedor" (refutado por
  medición). Umbral v1 aprobado por eldaniels. Corpus, carriles, lotes por episodio, piloto de
  modelos y alcance de amoxtli v0 fijados. Fuentes: `ia-files/b2/manifiesto.json` v3.4 y medición
  directa de `para_parse.jsonl`. Ninguna afirmación sobre el usuario incluida todavía: la
  extracción del carril A no se ha corrido.
