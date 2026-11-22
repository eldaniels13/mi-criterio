# 22-11-26 — Ecosistema soberano móvil-escritorio (GrapheneOS + Arch Linux + agentes locales)

**Fecha de corte:** 2026-11-22 · **Herramienta:** no declarada (respuesta de IA pegada por eldaniels)
**Lente(s):** P2 principal × P8, P6 secundarios
**Estado global:** 🟡 investigación consolidada — **nada comprado, nada instalado, nada medido**

> ⚠️ **Advertencia de verificación.** Este documento es una investigación de escritorio.
> Ninguna afirmación de hardware, precio, repositorio o comportamiento de GrapheneOS fue
> verificada contra fuente primaria en esta sesión. La matriz de fuentes (§5) usa URLs a
> nivel de dominio (`https://github.com`, `https://reddit.com`), no enlaces canónicos: no
> permite re-verificar los datos tal como están. Antes de comprar o de escribir código,
> auditar (§7, paso 3). Regla del repo: "diseñado" ≠ "medido".

---

## 1 · Objetivo y motivación

**Objetivo:** diseñar e implementar un ecosistema móvil + escritorio libre de telemetría,
soberano, seguro y privado, con tres capacidades simultáneas:

1. Banca comercial MX funcional, **aislada** del sistema base.
2. Apps open source locales (mapas offline, mensajería P2P/cifrada).
3. Sincronización bidireccional de repositorios locales y agentes de IA (OpenCode, Hermes)
   entre un Google Pixel con GrapheneOS y la estación de trabajo Arch Linux (`fibonacci`).

**Contexto geográfico / operativo:** México — compatibilidad bancaria MX y canales de
distribución locales.

**Motivación:** hoy el móvil es el eslabón con más telemetría y menos control del stack
personal. El escritorio ya está endurecido (ver `proyectos/P2/arch_linux_security_audit_2026-05-23.md`);
el móvil no.

---

## 2 · Hardware validado (costo-beneficio 2026)

Criterio: variantes **desbloqueadas de fábrica** (Factory Unlocked / OEM Unlockable) que
admitan GrapheneOS con seguridad de hardware completa — coprocesador Titan M2, soporte
oficial de 7 años, ARMv9 con Memory Tagging Extension (MTE) activo por defecto.

| Modelo | SoC / RAM | Batería / Pantalla | Soporte oficial | Precio ref. (MXN, 22-11-26) | Evaluación técnica |
|---|---|---|---|---|---|
| Google Pixel 10a (128 GB) | Tensor G4 / 8 GB | 5,100 mAh / 6.3" OLED 120 Hz | Hasta marzo 2033 | $9,549 (Amazon MX) · $10,799 (Telcel) | Mejor relación calidad-precio y autonomía. Ideal si los agentes corren vía SSH/gateway o tareas ligeras. |
| Google Pixel 10 (128 GB) | Tensor G5 (3 nm) / 12 GB | 4,970 mAh / 6.3" OLED 120 Hz | Hasta agosto 2032 | $12,998 (Amazon MX) · $14,099 (Cyberpuerta) | Recomendado para carga pesada local. 12 GB de RAM dan holgura para proot-distro, contenedores y múltiples perfiles activos. |
| Google Pixel 9a (128 GB) | Tensor G4 / 8 GB | 5,100 mAh / 6.3" OLED 120 Hz | Hasta marzo 2032 | $7,799 (Telcel) | Alternativa económica. Mismo SoC y batería que el 10a, con 1 año menos de soporte y Gorilla Glass 3. |

**Restricción crítica de adquisición:** evitar estrictamente variantes de operadoras
estadounidenses (ej. Verizon) — bloquean permanentemente el desbloqueo del bootloader
(OEM Unlocking) e impiden instalar GrapheneOS.

**Lectura BBB (P4):** el 9a es el mínimo funcional; el 10a compra un año más de soporte por
~$1,750; el 10 duplica RAM por ~$3,450 sobre el 10a. La RAM solo se justifica si se decide
correr inferencia local en el teléfono, no si los agentes se delegan a `fibonacci`.

**Precios no verificados:** son referencias de la investigación, con fecha de consulta
declarada. Re-cotizar antes de comprar; los precios MX se mueven rápido.

---

## 3 · Arquitectura de referencia (estado del arte 2026)

La investigación concluye que **no existe un instalador monolítico único**; cada capa ya
tiene implementaciones probadas y documentadas por la comunidad.

### A · Aislamiento de perfiles y compatibilidad bancaria (GrapheneOS)

- **Perfil principal (Owner — cero Google).** Aloja el stack soberano:
  - Organic Maps / OsmAnd — mapas vectoriales offline de México.
  - Proton Mail.
  - Telegram FOSS vía F-Droid/Obtainium (sin rastreadores).
  - Bitchat — mensajería mesh Bluetooth LE offline, vía F-Droid/GitHub.
  - Termux.
  - Syncthing-Fork.
- **Perfil secundario (banca y servicios propietarios).** Sandboxed Google Play ejecutado
  como app estándar, sin privilegios de sistema. Permite apps bancarias mexicanas aisladas
  del sistema base y de los datos personales.
  - **Limitación conocida:** Google Wallet (pagos NFC) no opera por las verificaciones de
    integridad de hardware de Google.
  - *Nota de sanitización:* la fuente listaba 4 instituciones financieras concretas; se
    omiten por la regla de privacidad del repo (nada de nombres de institución financiera).

### B · Ejecución de agentes locales en móvil (Hermes y OpenCode)

1. **Hermes Agent en GrapheneOS**
   - **Vía terminal Debian nativa de GrapheneOS:** reportado en r/LocalLLaMA (julio 2026),
     ejecutando Hermes dentro del entorno Linux nativo de GrapheneOS, conectado por túnel
     seguro a un gateway remoto en laptop (`llama.cpp`) para inferencia rápida y
     transcripción por voz.
   - **Vía Termux + proot-distro:** el repo `User17745/run-agents-on-android`
     (`HERMES_AGENT_ANDROID_TERMUX.md`) trae scripts automatizados para desplegar
     `hermes-agent` dentro de Debian en Termux con wrappers nativos, sin root.
2. **OpenCode en Termux**
   - **Binario nativo aarch64:** `guysoft/opencode-termux` — compilado y distribuido para
     ejecución directa en Android/GrapheneOS.
   - **Ejecución aislada (UDocker / proot-distro) vs. cliente remoto (SSH + tmux):**
     documentado en DEV Community y Cosyra. Mapea almacenamiento compartido a
     `/home/opencode/workspace`, o delega la ejecución persistente a la estación Arch Linux
     vía SSH para evadir el Phantom Process Killer de Android.

### C · Sincronización P2P y repositorios (Arch Linux ↔ GrapheneOS)

- **Capa de red:** túnel cifrado punto a punto con WireGuard o Tailscale, configurado como
  **Always-on VPN** en GrapheneOS. Los servicios locales se bindean exclusivamente a
  `127.0.0.1` o a la interfaz virtual de la VPN (guía "Hardened Mobile Dev" de SitePoint).
- **Sincronización P2P:** `syncthing` como `systemd --user` en Arch Linux y en Termux, con
  optimización de batería desactivada en Android y wakelocks de Termux.
- **Control de versiones sobre almacenamiento compartido:** para sortear los permisos POSIX
  de `/sdcard/` (donde Syncthing escribe), usar
  `git init --separate-git-dir` con el directorio `.git` dentro del espacio nativo privado de
  Termux (`$HOME/.git-repos/`) y el work-tree sincronizado en `/sdcard/`.

---

## 4 · Oportunidad de diseño: el vacío técnico

Los componentes individuales funcionan, pero **falta la capa de orquestación, consistencia de
estado y despliegue declarativo entre ambos nodos**.

### Tesis central

Construir un puente declarativo y determinista (`arch-graphene-bridge`) no es redundante:
resuelve tres fallos estructurales documentados al acoplar sistemas móviles sin root con
estaciones Linux de desarrollo continuo.

#### Fallo 1 — Consistencia y condiciones de carrera (Syncthing vs. Git vs. agentes)

- **Evidencia:** Syncthing opera a nivel de sistema de archivos (eventos `inotify` y marcas
  de tiempo); Git opera sobre un DAG de objetos inmutables en `.git/`. Si OpenCode o Hermes
  modifican archivos en el móvil mientras `fibonacci` está suspendida, y a la vez hay cambios
  en escritorio, Syncthing genera archivos `.sync-conflict-*` que corrompen el estado limpio
  del work-tree de Git o confunden el contexto de los agentes.
- **Oportunidad:** protocolo de arbitraje y bloqueo transaccional (hooks de Git + scripts
  pre/post-ejecución en Termux/Arch) que pause o sincronice atómicamente antes de invocar al
  agente, o que canalice los cambios del móvil por ramas efímeras automatizadas
  (`mobile-agent/<timestamp>`) en lugar de sobrescribir la rama principal vía P2P crudo.

#### Fallo 2 — Ciclo de vida de procesos en Android (Phantom Process Killer y Doze)

- **Evidencia:** desde Android 12+ (heredado por GrapheneOS) el SO limita a **32 procesos
  hijos** en segundo plano y suspende sockets de red en modo Doze, interrumpiendo sesiones
  largas de agentes o demonios de sincronización si no se gestionan explícitamente.
- **Oportunidad:** daemon supervisor ligero en Termux (`termux-services`/runit con
  `termux-wake-lock` dinámico) acoplado por SSH/WireGuard a Arch Linux, capaz de delegar
  inferencia o compilación al nodo Arch cuando hay conectividad y degradar con gracia a modo
  local offline (modelos cuantizados ligeros o cola de tareas) cuando el móvil se desconecta.

#### Fallo 3 — Ausencia de infraestructura como código (IaC) reproducible

- **Evidencia:** todas las guías actuales (SitePoint, adyxax.org, kraftnix.dev,
  run-agents-on-android) requieren decenas de pasos manuales imperativos: generación manual
  de llaves GPG/SSH, edición manual de `config.xml` de Syncthing, variables de entorno en
  Termux y reglas de firewall `nftables`/`ufw` en Arch. Eso introduce errores humanos que
  amplían la superficie de ataque.
- **Oportunidad:** repositorio declarativo (Ansible, Nix/Home-Manager o scripts POSIX
  idempotentes) que aprovisione ambos extremos desde una sola fuente de verdad:
  - reglas de firewall restrictivas en Arch Linux,
  - unidades systemd,
  - perfiles de Syncthing con exclusiones de `.git` preconfiguradas,
  - wrappers seguros para OpenCode/Hermes.

---

## 5 · Matriz de fuentes para contraste y validación

> Reproducida tal cual la entregó la investigación. **Limitación:** son URLs de dominio, no
> enlaces canónicos; no permiten re-verificar el dato sin volver a buscar. No se inventaron
> rutas para "arreglarlas".

### A · Documentación oficial y seguridad base

1. **GrapheneOS** — FAQ y arquitectura de seguridad (Sandboxed Google Play, MTE, perfiles):
   `https://grapheneos.org`
2. **ArchWiki** — Syncthing (servicios `systemd --user`, seguridad y puertos):
   `https://archlinux.org`

### B · Agentes de IA locales en GrapheneOS / Android (OpenCode y Hermes)

3. **Reddit (r/LocalLLaMA)** — Hermes Agent en la terminal Debian nativa de GrapheneOS +
   gateway `llama.cpp`: `https://reddit.com`
4. **GitHub `User17745/run-agents-on-android`** — guía y scripts de `hermes-agent` en Termux
   con proot-distro: `https://github.com`
5. **GitHub `guysoft/opencode-termux`** — binarios nativos aarch64 de OpenCode para Termux:
   `https://github.com`
6. **DEV Community (`voyeg3r`)** — ejecución nativa de OpenCode en Termux: `https://dev.to`
7. **Cosyra** — despliegue de OpenCode en Android (UDocker, mapeo de volúmenes, SSH + tmux):
   `https://cosyra.com`

### C · "Hardened Mobile Dev", Syncthing y Git sin root

8. **SitePoint** — *Hardened Mobile Dev: A Termux & Docker Guide for GrapheneOS*
   (VPN Always-on, aislamiento a `127.0.0.1`, GPG/pass): `https://sitepoint.com`
9. **adyxax.org** — Syncthing automatizado desde Termux (gestión de energía y demonios):
   `https://adyxax.org`
10. **kraftnix.dev** — sincronización entre perfiles aislados de GrapheneOS con Syncthing:
    `https://kraftnix.dev`
11. **Medium (Askar Zhakenov)** — `--separate-git-dir` y Git LFS en Termux sobre
    almacenamiento compartido Android: `https://medium.com`

### D · Referencias comerciales de hardware (verificación de precios MX)

12. **Amazon México** — Pixel 10 (128 GB / 12 GB RAM): `https://amazon.com.mx`
13. **Cyberpuerta** — Pixel 10 5G (128 GB / 12 GB RAM): `https://cyberpuerta.mx`
14. **Telcel Tienda en Línea** — Pixel 10a (128 GB): `https://telcel.com`
15. **Telcel Tienda en Línea** — Pixel 9a (128 GB): `https://telcel.com`

---

## 6 · Estado real verificado al cerrar

| Componente | Estado | Verificado cómo |
|---|---|---|
| Decisión de hardware | 🟡 3 candidatos, sin compra | solo tabla de precios de la investigación |
| GrapheneOS instalado | 🔴 no | no hay dispositivo |
| Perfiles Owner / banca | 🔴 no | depende de hardware |
| Sandboxed Google Play | 🔴 no | depende de hardware |
| Termux / proot-distro / Hermes / OpenCode en móvil | 🔴 no | solo fuentes de terceros |
| Syncthing Arch ↔ móvil | 🔴 no | hoy Syncthing solo opera laptop-tme (Windows) ↔ fibonacci, y sigue pendiente de re-enlazar |
| `arch-graphene-bridge` | 🔴 no existe | repo propuesto, ni scaffold |
| WireGuard / Tailscale | 🔴 no | **contradice la decisión vigente "VPN: NO usar" (ago-2026)** — ver §7 |

**Lo que NO quedó resuelto:** todo lo operativo. No hay dispositivo, ni cuenta, ni
verificación de que los repos de terceros existan o funcionen hoy.

---

## 7 · Decisiones, tensiones y siguientes pasos

### Decisiones tomadas

- [x] GrapheneOS sobre Android de fábrica — *porque* es el único camino con MTE + Titan M2 +
      7 años de soporte sin telemetría de OEM.
- [x] Aislar banca en un perfil secundario con Sandboxed Google Play — *porque* permite banca
      MX sin contaminar el perfil Owner; se acepta perder Google Wallet/NFC.
- [x] No comprar variantes de operadora US — *porque* el bootloader queda bloqueado para
      siempre.
- [ ] Decisión abierta — **modelo**: 9a (mínimo), 10a (soporte) o 10 (RAM para inferencia
      local). Se cierra al decidir si el teléfono infiere o solo orquesta.

### Tensión detectada contra decisiones vigentes del repo

1. **VPN.** La arquitectura propone WireGuard/Tailscale always-on. La decisión de agosto 2026
   es **"VPN: NO usar, no reabrir"** (`COSMIC_setup_custom.md` §11.5,
   `arch_linux_security_audit` §VPN). El caso móvil es distinto: no es VPN comercial de
   privacidad, es un túnel de administración entre dispositivos propios. **Hay que decidirlo
   explícitamente** antes de escribirlo como arquitectura; no asumir que la decisión vieja
   aplica igual.
2. **Syncthing.** Ya hay un pendiente abierto de re-enlazar laptop-tme ↔ fibonacci
   (`ToDo`, sección TME). Este proyecto suma un tercer nodo; conviene no arrancar el móvil
   antes de cerrar el perímetro LAN-only existente.
3. **Hardware.** El criterio BBB y la regla "no subir de peldaño sin evidencia de uso diario"
   (`HANDOFF_LLM_agentico_local.md` §8) aplican: comprar Pixel es un gasto de ~$8–13k MXN sin
   ingreso digital activo todavía.

### Pendientes accionables (candidatos a ToDo)

1. [ ] Auditar las 15 fuentes de §5 — reemplazar URLs de dominio por enlaces canónicos y
       marcar cuáles siguen vivas (empezar por `grapheneos.org/faq` y los dos repos de GitHub).
2. [ ] Verificar en fuente primaria: ¿GrapheneOS tiene terminal Debian nativa? ¿qué versión?
       ¿el límite de 32 procesos sigue vigente en Android 16/GrapheneOS actual?
3. [ ] Re-cotizar los 3 Pixel en Amazon MX / Cyberpuerta / Telcel y decidir modelo.
4. [ ] Resolver la tensión VPN: decidir si el túnel de administración entre dispositivos
       propios queda fuera de la decisión "NO VPN" (y documentarlo).
5. [ ] Cerrar primero el pendiente Syncthing laptop-tme ↔ fibonacci antes de sumar el móvil.
6. [ ] Si se aprueba: diseñar el protocolo de arbitraje Git + Syncthing y el layout de
       `arch-graphene-bridge` (va en repo propio en `~/Codes/`, no aquí).

### Opciones que la investigación dejó sobre la mesa

- Exportar el documento a `.md`/`.pdf` — **resuelto por este ingreso**: ya vive en el repo.
- Pasar al diseño técnico del protocolo de arbitraje + estructura del repo.
- Auditar seguridad de alguna fuente antes de escribir código.

**Recomendación:** auditar fuentes (paso 1–2) **antes** del diseño técnico. Diseñar el puente
sobre repos y capacidades no verificadas repetiría el patrón `[!]` del perfil: sistemas antes
de validar factibilidad.

---

## 8 · Regla de oro para quien retome esto

1. **Nada de esto está medido.** Es una hipótesis de arquitectura con precios de referencia.
2. **No comprar el Pixel hasta auditar las fuentes y decidir si infiere o solo orquesta.**
3. **La decisión "VPN: NO" no se reabre por accidente**: el túnel entre dispositivos propios
   es un caso nuevo y necesita decisión propia.
4. **El código va a `~/Codes/arch-graphene-bridge`, no a `mi-criterio`.**

---

## 9 · Datos duros a preservar

```
Hardware (precios 22-11-26, MXN)
  Pixel 10a 128 GB · Tensor G4 · 8 GB · 5,100 mAh · 6.3" OLED 120 Hz · soporte mar-2033
    $9,549 Amazon MX · $10,799 Telcel
  Pixel 10  128 GB · Tensor G5 3 nm · 12 GB · 4,970 mAh · 6.3" OLED 120 Hz · soporte ago-2032
    $12,998 Amazon MX · $14,099 Cyberpuerta
  Pixel 9a  128 GB · Tensor G4 · 8 GB · 5,100 mAh · 6.3" OLED 120 Hz · soporte mar-2032
    Gorilla Glass 3 · $7,799 Telcel
  Común: Titan M2 · ARMv9 · MTE por defecto · 7 años de soporte oficial
  Prohibido: variantes de operadora US (Verizon) → bootloader bloqueado permanente

Comandos / rutas citados
  git init --separate-git-dir
  $HOME/.git-repos/            (dir .git privado de Termux)
  /sdcard/                     (work-tree sincronizado, permisos POSIX restringidos)
  /home/opencode/workspace     (mapeo de volumen UDocker)
  127.0.0.1                    (bind exclusivo de servicios)
  mobile-agent/<timestamp>     (rama efímera propuesta para cambios del móvil)
  .sync-conflict-*             (artefacto de Syncthing que rompe el work-tree)

Límites de plataforma
  Android 12+ → máx. 32 procesos hijos en background (Phantom Process Killer)
  Doze → suspende sockets de red
  Sandboxed Google Play → sin privilegios de sistema; Google Wallet/NFC no funciona

Repos y guías citadas
  User17745/run-agents-on-android → HERMES_AGENT_ANDROID_TERMUX.md
  guysoft/opencode-termux → binario aarch64
  SitePoint "Hardened Mobile Dev: A Termux & Docker Guide for GrapheneOS"
  adyxax.org · kraftnix.dev · Medium/Askar Zhakenov (--separate-git-dir + Git LFS)
  Cosyra · DEV Community/voyeg3r

Apps del perfil Owner
  Organic Maps · OsmAnd · Proton Mail · Telegram FOSS (F-Droid/Obtainium) ·
  Bitchat (mesh BLE) · Termux · Syncthing-Fork
```

---

## 10 · Destino sugerido

**Doc canónico:** `proyectos/P2/ecosistema_soberano_movil_escritorio.md` — no existe canónico
de móvil/GrapheneOS; `HANDOFF_LLM_agentico_local.md` es del stack Arch y no cubre Android.
**Actualiza `perfil_maestro`:** sí — §04 Hardware (candidatos Pixel) y §03 Stack (Termux/
GrapheneOS como entorno en evaluación). Señalar, no editar.
**Código a extraer:** `~/Codes/arch-graphene-bridge` (repo propio), si se aprueba el diseño.
**Insight cross-lens:** P2 × P8 — la soberanía del escritorio ya está resuelta; el móvil es
el último punto ciego, y su límite no es criptográfico sino de **ciclo de vida de procesos**
(Android mata lo que el escritorio da por sentado).
