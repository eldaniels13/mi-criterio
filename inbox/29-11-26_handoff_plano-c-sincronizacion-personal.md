# 29-11-26 — Plano C de sincronización personal (fibonacci ↔ Cacahuatote)

**Fecha de corte:** 2026-11-29 · **Herramienta:** OpenCode (DeepSeek V4.1 Flash)
**Lente(s):** P2 principal × P8, P6 secundarios
**Estado global:** 🟡 diseño cerrado — implementación no iniciada; una decisión de arquitectura abierta

---

## 1 · Objetivo y motivación

**Objetivo:** diseñar el plano C de sincronización personal entre `fibonacci` (Arch, LUKS) y
`Cacahuatote` (Cubot KingKong 8), con Syncthing como transporte, reusando las reglas ya
cerradas en TME_GA para los planos A y B. Sin implementar nada.

**Identificador estándar del nodo móvil:** `Cacahuatote` es el nombre canónico del dispositivo
Cubot KingKong 8 de eldaniels. Todo el plano C usa `Cacahuatote`; `movil-kingkong` queda
retirado como nombre de nodo.

**Motivación — por qué, no sólo qué:** hoy el móvil ya escribe en `~/sync/phone-uploads`, pero
esa carpeta no tiene `.stignore`, no tiene versionado y comparte daemon Syncthing con el
perímetro laboral (`tme-ventas`). El riesgo no es perder archivos: es que el plano personal y
el laboral compartan identidad de dispositivo, configuración y errores operativos.

| Driver | Detalle |
|---|---|
| Perímetro | El plano C no debe compartir nada con los planos A/B de TME_GA |
| Entrada móvil | El teléfono es nodo de entrada, no nodo de trabajo ni segunda fuente de verdad |
| Duplicados | Ya hay un `COSMIC_setup_custom.md` divergente entre el móvil y el repo |
| Datos en reposo | Un recibo PDF vive en una carpeta de teléfono sin cifrado de disco garantizado |

---

## 2 · Estado real verificado al cerrar

| Componente | Estado | Verificado cómo |
|---|---|---|
| `~/sync/phone-uploads` | 🟡 existe, sin higiene | `find` + `ls -la`: 4 archivos, `.stfolder`, sin `.stignore`, sin versionado |
| `~/sync/tme-ventas` | ✅ existe y versiona | `config.xml`: `tme-puente-fibonacci`, `sendreceive`, `simple` 5 copias |
| Daemon Syncthing | ✅ activo, pero compartido | `systemctl --user status syncthing`: activo desde 2026-11-25 08:25:58 CST |
| Instancia Syncthing separada para C | 🔴 no existe | solo hay una instancia; `config.xml` contiene ambos perímetros |
| Endurecimiento LAN-only | 🔴 no aplicado | `globalAnnounceEnabled`, `relaysEnabled`, `natEnabled`, `crashReportingEnabled` = `true` |
| Documentos canónicos del plano C | 🔴 no creados | `proyectos/P2/plano_c_sincronizacion_personal.md` no existe |
| `mi-criterio` en el móvil | 🔴 no existe (correcto) | el teléfono solo comparte `phone-uploads`; no hay `.git` en la carpeta |
| TME_GA local | 🔴 no está en esta máquina | `~/Documents/Chamba/TME Glass Americas` y `~/Codes/TME_GA` no existen |

**Lo que NO quedó resuelto:** la decisión instancia separada vs daemon compartido; el drenaje de
los 4 archivos sueltos; el `.stignore`; el versionado; el emparejamiento del teléfono con una
identidad nueva; el comportamiento fuera de la LAN; la verificación de que la ruta Android de
Syncthing-Fork sea la declarada.

---

## 3 · Archivos tocados — con ruta verificada

| Ruta | Acción | Qué cambió y por qué |
|---|---|---|
| `inbox/29-11-26_handoff_plano-c-sincronizacion-personal.md` | creado | este handoff |

**Cambios fuera del repo:** ninguno. No se modificó `~/.local/state/syncthing/config.xml`, no se
tocaron unidades systemd, no se creó ninguna carpeta, no se emparejó ningún dispositivo.

**Archivos leídos para el diseño (no modificados):**

- `AGENTS.md`, `AGENTS.global.md`, `ToDo_global_eldaniels.md`, `.gitignore`
- `inbox/10-10-26_handoff_sincronizar-herramientas.md`
- `inbox/22-11-26_handoff_ecosistema-soberano-movil-arch.md`
- `proyectos/P2/backup_cualquier_dispositivo_runbook.md`
- `~/sync/phone-uploads/*` y `~/sync/tme-ventas/.stignore`
- `~/.local/state/syncthing/config.xml`

---

## 4 · Evaluado y descartado

| Opción / intento | Veredicto | Razón |
|---|---|---|
| Separar perímetros por dispositivo | ❌ descartado | El perímetro es una clase de dato; un mismo nodo (`fibonacci`) participa en varios |
| Un solo daemon Syncthing para A/B/C | 🔶 evaluado, no adoptado | Aísla carpetas, pero comparte `config.xml`, identidad y opciones globales; contradice "no comparte nada" |
| Instancia Syncthing separada para `PER` | 🔶 recomendada, sin aprobar | Aísla configuración y dispositivo; costo: una unidad `systemd --user` y ~70 MB RAM |
| Sincronizar el repo `mi-criterio` por Syncthing | ❌ descartado | Git es el transporte canónico; Syncthing genera `.sync-conflict-*` que rompen el work-tree |
| `phone-uploads` en `sendreceive` | ❌ descartado | Permite que fibonacci escriba en el teléfono; se propone `sendonly` móvil / `receiveonly` fibonacci |
| Runbook separado de drenaje | 🔶 diferido | Vive en `PLC-PER-001 §4` hasta que se ejecute dos veces y crezca; evita doc sprawl |
| Túnel/VPN para sincronizar fuera de LAN | ⚠️ fuera de alcance | No reabre por accidente la decisión "VPN: NO usar"; es un caso nuevo que requiere decisión propia |
| Estandarizar el nodo móvil como `Cacahuatote` | ✅ adoptado | Es la etiqueta ya existente en Syncthing; evita dos nombres para el mismo dispositivo |

**Suposiciones que resultaron falsas:**

- "`phone-uploads` ya está limpia porque existe": no tiene `.stignore`, no tiene versionado y
  está en `sendreceive`.
- "El `COSMIC_setup_custom.md` del móvil es el mismo del repo": no. Hash móvil
  `3cea9745…` vs repo `fd962afb…`.
- "Los documentos de TME_GA están disponibles localmente para reusar el formato exacto": no
  existen en esta máquina; el diseño se basó en las reglas descritas en la sesión y en el
  handoff del 10-10-26.

---

## 5 · Decisiones tomadas

- [x] Diseñar sin implementar — *porque* la instrucción fue explícita y el repo exige separar
      "diseñado" de "medido".
- [x] Separar por perímetro de datos, no por dispositivo — *porque* `fibonacci` participa en
      `PER-CAN`, `PER-ING` y `LAB` con niveles de confianza distintos.
- [x] `Cacahuatote` es el identificador estándar del nodo móvil (Cubot KingKong 8) — *porque*
      ya es la etiqueta de Syncthing y elimina la ambigüedad entre `movil-kingkong` y
      `Cacahuatote`.
- [x] Cabecera canónica de 3 líneas en texto plano (`id · snapshot · owner · estado`),
      append-only con secciones de propiedad, sin front-matter YAML — *porque* es la regla ya
      cerrada en TME_GA y es parseable sin dependencias.
- [x] Hash de snapshot en todo documento que describa un archivo vivo — *porque* el contenido
      manda, no el nombre ni la fecha.
- [x] `PER-CAN` se transporta por git; el teléfono nunca clona el repo — *porque* el móvil es
      entrada, no nodo de trabajo.
- [x] `PER-ING` es bandeja, no archivo; retención objetivo ≤ 7 días o ≤ 10 archivos — *porque*
      una carpeta de entrada permanente se convierte en segunda fuente de verdad.
- [x] Prohibido sincronizar `LAB`/Swiftask, secretos, financiero real, estado de sistema,
      búsqueda de empleo y artefactos de Syncthing — *porque* el teléfono no tiene cifrado de
      reposo garantizado y el perímetro laboral es auditorable.
- [ ] **Decisión abierta:** instancia Syncthing separada para `PER` (recomendada) vs daemon
      compartido con separación lógica. Falta aprobación de eldaniels.
- [ ] **Decisión abierta:** LAN-only y qué pasa cuando el teléfono sale de casa. Falta decidir
      si el ingress solo ocurre en casa o si se justifica un túnel entre dispositivos propios.
- [ ] **Decisión abierta:** drenaje de los 4 archivos actuales y reconciliación del COSMIC
      divergente. Falta ejecutarlo.

**Punto ciego `[!]`:** se diseñó el sistema antes de medir el volumen real de entrada del móvil.
Los umbrales de 25 MB, 7 días y 10 archivos son propuestas razonadas, no datos. Medir dos
semanas antes de congelarlos.

---

## 6 · Siguientes pasos

1. [ ] Resolver la decisión de arquitectura: **instancia `PER` separada** (recomendada) o
       **daemon compartido** con acoplamiento documentado. Sin esto no se toca Syncthing.
2. [ ] Reconciliar el COSMIC divergente:
       `diff -u ~/Codes/mi-criterio/proyectos/P2/COSMIC_setup_custom.md ~/sync/phone-uploads/COSMIC_setup_custom.md`
       El canónico es el del repo; la copia del móvil se descarta o se archiva como evidencia.
3. [ ] Drenar los otros 3: promover `consumo_modelos_ia_2026.md` a P2/P8, fusionar
       `federacion_contexto_controlado_mi_criterio.md` con `inbox/10-10-26_handoff_claude-ai-web.md`,
       mover el recibo PDF al almacén financiero privado y borrarlo del teléfono.
4. [ ] Crear los documentos canónicos `PLC-PER-001`, `INV-SYN-001` y `TPL-MOV-001` con la
       cabecera de 3 líneas; actualizar `_index.md`.
5. [ ] Desplegar `.stignore` en ambos nodos y registrar su hash en `INV-SYN-001`.
6. [ ] Si se aprueba la instancia separada: quitarla del daemon actual, crear la instancia `PER`,
       emparejar el teléfono con la identidad nueva y re-agregar la carpeta en la misma ruta.
7. [ ] Medir durante dos semanas: archivos/día, tamaño medio, conflictos. Recién entonces
       congelar umbrales de retención y tamaño.

**Bloqueadores:** la decisión de instancia y la aprobación para tocar Syncthing. El plano B no
debe enterarse de ningún cambio hasta que la instancia `PER` exista.

**Riesgo mayor:** emparejar el teléfono con la instancia equivocada o mover la carpeta sin
quitarla antes del daemon actual. Produce dos indexadores sobre la misma ruta y conflictos
silenciosos. Verificar con `systemctl --user status` y la GUI antes de re-agregar.

---

## 7 · Regla de oro para quien retome esto

1. No encender ni re-emparejar Syncthing hasta decidir instancia y drenar los 4 archivos.
2. El teléfono es entrada, no repo: nunca `.git`, llaves ni secretos.
3. `tme-ventas` y `Laptop-Ventas` no se tocan desde el plano C.

---

## 8 · Datos duros a preservar

```
Rutas
  ~/sync/phone-uploads
  ~/sync/tme-ventas
  ~/sync/phone-uploads/.stfolder/syncthing-folder-f748eb.txt
  ~/.local/state/syncthing/config.xml          (11915 bytes, mtime 2026-11-27 13:22)
  ~/.config/systemd/user/                      (sin unidad syncthing propia; usa la de /usr/lib)

Hashes sha256 observados (2026-11-29)
  consumo_modelos_ia_2026.md                     8e4f9f56593e84dfc37ac184259bc990aaa049bacf7696d26218029a72fea342
  COSMIC_setup_custom.md (móvil)                 3cea97455eea21e173b147e59db9af63f09940c91641616dacb49f9d45089c05
  COSMIC_setup_custom.md (repo)                  fd962afbdb3b5c1a953afa060ae256a7f176c3f167fce674e0125522731f8e79
  federacion_contexto_controlado_mi_criterio.md  308f552a96d1ac1927ef47605f238fcf19e56ac58b1485d4ef4430c43eefa458
  Receipt_24Jul2026_165144.pdf                   2934e9ad9457dc6ef9d3a7eb6a18275fbe747737e1fc6ed6845d9835a10d746b

Tamaños / fechas
  consumo_modelos_ia_2026.md          6799 B   2026-10-02 08:25
  COSMIC_setup_custom.md (móvil)     55417 B   2026-09-16 21:53
  federacion_contexto...md           17647 B   2026-10-10 12:27
  Receipt_24Jul2026_165144.pdf      170198 B   2026-10-28 08:34

Syncthing
  servicio: syncthing.service --user, activo desde 2026-11-25 08:25:58 CST
  folder phone-uploads:        id hzyzm-x2yp4, sendreceive, sin versionado, sin .stignore
  folder tme-puente-fibonacci: id dmypq-tgrfj, sendreceive, versionado simple 5, .stignore 136 B
  dispositivos etiquetados: fibonacci · Laptop-Ventas · Cacahuatote
  opciones globales: globalAnnounceEnabled=true · localAnnounceEnabled=true ·
                     relaysEnabled=true · natEnabled=true · crashReportingEnabled=true ·
                     urAccepted=-1 · autoUpgradeIntervalH=12

Diseño propuesto (no implementado)
  perímetros: PER-CAN · PER-ING · LAB · SYS · FIN
  nodos: N-FIB fibonacci · N-MOB Cacahuatote · N-LAB laptop-ventas (fuera de C)
  carpeta: SYN-PER-ING-01, móvil sendonly / fibonacci receiveonly, versionado simple 5
  documentos: PLC-PER-001 · INV-SYN-001 · TPL-MOV-001
```

---

## 9 · Destino sugerido

**Doc canónico:** `proyectos/P2/plano_c_sincronizacion_personal.md` (`PLC-PER-001`), más
`P8_Backup_Wiki/inventario_sync_personal.md` (`INV-SYN-001`) y
`inbox/_PLANTILLAS/captura_movil.md` (`TPL-MOV-001`). Crear, no fusionar: no existe canónico de
sincronización personal.

**Actualiza `perfil_maestro`:** no. No cambió hardware, stack ni criterio; el Cubot ya está en
§04 y Syncthing ya está en §03.

**Código a extraer:** ninguno todavía. Si la instancia separada se aprueba, la unidad
`systemd --user` y el `.stignore` pueden vivir en `~/Codes/` como repo propio; no en
`mi-criterio`.

**Insight cross-lens:** P2 × P8 — el perímetro de datos es una propiedad del dato, no del
dispositivo. El mismo `fibonacci` puede pertenecer a tres perímetros sin contaminarlos, siempre
que el transporte (carpeta, instancia, credenciales) sea distinto por perímetro.
