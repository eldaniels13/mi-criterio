# 12-12-26 — Consolidación de tenochtitlan, backup fibonacci y purga de PII

**Fecha de corte:** 2026-12-12 · **Herramienta:** OpenCode
**Lente(s):** P8 principal × P2
**Estado global:** ✅ completado (queda 1 decisión externa de push y 1 fix de Hermes)

---

## 1 · Objetivo y motivación

**Objetivo:** cerrar la recuperación de FAM-32 en lo local (borrar raw y copias
locales ya verificadas), refrescar el backup cifrado de fibonacci (Capa A), y
eliminar del repo público la PII del tercero que había quedado en el historial.

**Motivación:** el disco de trabajo acumulaba ~90 GB en copias de recuperación ya
redundantes (`backupGABY` 68 GB, raw PhotoRec 21 GB); el backup de fibonacci tenía
agosto como última versión; y el listado de FAM-32 (con apellidos y rutas
`/home`, hashes y nombres de documentos personales) seguía commiteado en `main`.

| Driver | Detalle |
|---|---|
| Espacio | Liberar `~/Documents` y el disco de backup |
| Integridad | Tener una Capa A verificada por hash, no por fecha |
| Privacidad | El repo es público; la PII de un tercero no puede quedar en el historial |
| Reversibilidad | No borrar nada irreemplazable sin verificación byte a byte |

---

## 2 · Estado real verificado al cerrar

| Componente | Estado | Verificado cómo |
|---|---|---|
| Backup fibonacci | ✅ | `respaldar-fibonacci --verificar` → «los 26 905 archivos coinciden», 8.9 GB |
| `sistema.tar.gz` | ✅ | 9.4 KB, 15 rutas exactas (`tar -tzf`), hash incluido en manifiesto regenerado |
| tenochtitlan | ✅ | `df -h` → 466 G, 215 G usados, **252 G libres (47 %)** |
| GABY local | ✅ borrado | `ls` → «No such file or directory»; copia en tenochtitlan (61 GB, 18 019 archivos) |
| GABY cuarentena | ✅ | manifiesto: 4 104 archivos → **0 únicos** (100 % redundante) |
| FRIDA raw | ✅ borrado | `sudo rm -rf`; tenochtitlan sin `backupFRIDA_trabajo/` |
| FRIDA residuo | ✅ | 7 630 docs únicos, 3.4 GiB, en `backupFRIDA/residual/`, 100 % verificado |
| FRIDA ZIP | ✅ | 47 entradas, 8.19 MB, sha256 `91c857da…c5592bb` |
| PII en historial | ✅ | `git log -S` sobre la ruta home y el usuario del tercero → vacío; 190→180 commits |
| Hermes | 🟡 | v0.23.6+3462; `default_model` de Ollama = `nomic-embed-text` (**embeddings, no LLM**) |

**Lo que NO quedó resuelto:**
- El push a GitHub no se ha hecho. La historia local está reescrita y **exige
  `--force-with-lease`**.
- FAM-32 nunca mandó la lista v4: la verificación de los 6 fills sigue abierta
  (no depende de nosotros).
- Hermes tiene el modelo mal configurado.
- La prueba de restauración real del backup (hardware/VM) sigue pendiente.

---

## 3 · Archivos tocados — con ruta verificada

| Ruta | Acción | Qué cambió y por qué |
|---|---|---|
| `P8_Backup_Wiki/tenochtitlan_inventario.md` | creado + corregido | inventario canónico del disco; corregidas cifras y borrados 12-dic |
| `recursos/guia_hermes.md` | creado | guía de estudio de Hermes Agent (instalación, comandos, ruta) |
| `ToDo_global_eldaniels.md` | modificado | cabecera 12-12, cierre FAM-32/GABY, rutas muertas, PII resuelta |
| `_index.md` | modificado | altas en *Soporte* (Hermes, tenochtitlan) + handoff |

**Cambios fuera del repo:**
- `/home/eldaniels/.config/respaldo/exclusiones.txt`: `+/Documents/backupGABY`
  y `+/Documents/backupFRIDA-recuperacion` (ya no se duplican en fibonacci).
- `/home/eldaniels/.config/respaldo/fuentes.txt`: alta de `.hermes/` (solo lo
  irreemplazable: `.env`, `config.yaml`, `SOUL.md`, `memories`, history, hooks, cron).
- Borrados: `~/Documents/backupGABY` (68 GB), `~/Documents/backupFRIDA-recuperacion`
  (9.1 MB), `~/photorec.{log,ses,se2,ses.bak}`.
- tenochtitlan: `backup-FAM-32_recup.zip` → `backupFRIDA/backupFRIDA_recup.zip`;
  raw `backupFRIDA_trabajo/home-final/` (21 GB) borrado.
- `/var/tmp/recup-meta/`: purgado por tmp; los `.py/.tsv/log` se perdieron, pero
  los scripts de recuperación viven en `backupFRIDA/scripts/` y `checkpoint/`.
- Historial git reescrito con `git filter-repo --invert-paths --force`.

---

## 4 · Evaluado y descartado

| Opción / intento | Veredicto | Razón |
|---|---|---|
| Conservar `backupGABY` local | ❌ | cuarentena demostrada 100 % redundante (0 únicos) |
| Conservar raw PhotoRec FRIDA | ❌ | residuo único ya consolidado y verificado (3.4 GiB) |
| Borrado simple del archivo PII (`git rm`) | ❌ | no lo saca del historial; se habría publicado en el push |
| `git filter-repo` sin `--force` | ❌ | aborta: «does not look like a fresh clone» |
| Segunda pasada para `estrella-roja` | ❌ descartada | decisión de eldaniels: es hostname, no PII |
| Cifrar GABY/FRIDA en tenochtitlan | ❌ | decisión: solo fibonacci cifrado |
| Cambiar de herramienta de backup | ❌ | `respaldar-fibonacci` ya funciona; solo se refresca |

**Suposiciones que resultaron falsas:**
- «Borrar el archivo del repo basta»: falso, el blob seguía en 2 commits.
- «No habrá force-push»: falso, `filter-repo` reescribió los 180 commits y el tip
  remoto `b92fced` quedó re-hasheado a `fec049c`.

---

## 5 · Decisiones tomadas

- [x] Purgar la PII con `git filter-repo --invert-paths` sobre las dos listas —
  *porque* `git rm` no toca el historial y el repo es público.
- [x] `estrella-roja` se conserva como hostname — *porque* no identifica al tercero.
- [x] GABY y FRIDA en claro en tenochtitlan; solo fibonacci cifrado — *porque* el
  cifrado de 100 GB extra no aporta frente al riesgo real.
- [x] Conservar el residuo de FRIDA (`residual/`) — *porque* FAM-32 nunca validó la
  lista v4, así que sigue siendo la única red de seguridad.
- [ ] Publicar con `git push --force-with-lease origin main` — falta decidir *cuándo*.

**Punto ciego `[!]`:** el impulso natural fue «documentar el plan» antes de medir;
aquí se invirtió el orden (verificar hashes y espacio primero) y por eso los docs
pudieron corregirse con hechos en vez de supuestos.

---

## 6 · Siguientes pasos

1. [ ] Publicar cuando eldaniels lo decida:
   `git fetch origin` y luego `git push --force-with-lease origin main`.
2. [ ] Arreglar Hermes: `hermes model` → elegir un LLM real (no `nomic-embed-text`);
   después `hermes doctor`.
3. [ ] Retomar Batch 2 con fresh start desde `mi-criterio`, tandas cronológicas
   (ver ToDo §H). La distribución es desigual: `claude_code_history` 295 vs
   `google_modo_ia` 28.
4. [ ] Prueba real de restauración del backup en hardware distinto o VM.
5. [ ] `veracrypt --text --dismount` al terminar el contenedor `fibonacci`.
6. [ ] (Externo) Cuando FAM-32 envíe la lista v4, confirmar los 6 fills y cerrar.

**Bloqueadores:** el push depende de una decisión explícita (reescribe lo publicado);
Batch 2 depende de definir el plan de subagentes; FAM-32 depende de un tercero.
**Riesgo mayor:** `--force-with-lease` sobre un remoto con commits nuevos. Mitigación:
`git fetch` antes, y el propio lease aborta si GitHub cambió.

---

## 7 · Regla de oro para quien retome esto

1. `origin/main` **no** se ha actualizado: el próximo push es `--force-with-lease`.
2. Nada se borra sin manifiesto que pruebe 0 únicos / hash verificado.
3. `estrella-roja` es hostname, no PII; no gastar otra pasada de `filter-repo`.
4. El residuo de FRIDA contiene nombres de terceros: jamás al repo público.

---

## 8 · Datos duros a preservar

```
Backup fibonacci: 26 905 archivos · 8.9 GB · --verificar limpio (2026-12-12)
sistema.tar.gz:   9.4 KB · 15 rutas · sha256 abee724928ef7d8e690ac457537d84eb91ae60a636fe06838df306bb48d78a19
Manifiesto:       /run/media/veracrypt1/fibonacci/MANIFIESTO.sha256 (26 905 líneas)
Contenedor:       backup_critico.vc · 161 GB (150 GiB) · 60 G usados / 91 G libres
tenochtitlan:     /dev/sdc2 · NTFS · UUID 7C6AE8D96AE890E6 · 215 G usados / 252 G libres (47 %)
GABY tenochtitlan: 61 GB · 18 019 archivos · cuarentena 4 104 → 0 únicos
FRIDA ZIP:        backupFRIDA/backupFRIDA_recup.zip · 47 entradas · 8.19 MB
                  sha256 91c857da79c9721467fb0d8bb4655962fa4980fc5136ebf658ecb1827c5592bb
FRIDA residuo:    7 630 docs · 3.4 GiB · backupFRIDA/residual/
Git:              filter-repo 190→180 commits · tip viejo b92fced → nuevo fec049c
                  HEAD local 7f64304 «docs(P7): renombrar ritual conversacional…»
Hermes:           v0.23.6+3462 · opencode-go/claude-haiku-5-5 · Ollama 127.0.0.1:11434
                  default_model = nomic-embed-text (MAL: es embeddings)
```

---

## 9 · Destino sugerido

**Doc canónico:** `P8_Backup_Wiki/tenochtitlan_inventario.md` (inventario) y
`P8_Backup_Wiki/P8_Backup_Seguridad_Digital_Maestro.md` (estrategia). Fusionar ahí;
no crear carpeta nueva.
**Actualiza `perfil_maestro`:** no (no cambió identidad, stack ni criterio).
**Código a extraer:** no.
**Insight cross-lens:** la disciplina de hash que usa P8 (verificar antes de borrar)
es la misma que P2 necesitará para validar la fusión sin pérdida del Batch 2.
