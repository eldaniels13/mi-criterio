# Incidente: freeze del sistema + pérdida del binario `claude`

**Fecha:** 11-12 de agosto de 2026
**Host:** fibonacci (Dell Latitude 5400, Arch Linux, COSMIC)

---

## 1. Resumen del incidente

Durante uso normal (batería entre 10-20%, YouTube en pantalla completa, Thunderbird, Firefox, terminales con Claude Code activos), el sistema entró en un estado de freeze:

- Video se congeló; audio Bluetooth siguió reproduciendo en loop (~1 segundo repetido).
- `Super+Ctrl+Esc` no tuvo respuesta.
- Se forzó apagado manteniendo el botón de encendido (hard power-off).

Al reiniciar: descifrado de disco exitoso, escritorio accesible, pero:

```
zsh: command not found: claude
```

Un soft reboot posterior no resolvió el problema.

---

## 2. Hipótesis del freeze (no confirmada a fondo)

Patrón típico de **hang del compositor/GPU**: el pipeline de audio (PipeWire/Bluetooth) es independiente del de video, por eso el audio siguió corriendo mientras el video y el input quedaban congelados. La transición de batería crítica (20%→10%) es sospechosa como disparador de un cuelgue en el driver i915, pero no se profundizó con `dmesg`/dumps de GPU en esta sesión.

---

## 3. Diagnóstico del binario faltante

### 3.1 Verificaciones descartadas

| Verificación | Resultado |
|---|---|
| `echo $PATH` | Contenía correctamente `~/.nvm/versions/node/v24.14.1/bin` |
| `npm ls -g --depth=0` | `@anthropic-ai/claude-code@2.1.221` **sí** listado |
| `pacman -Qs claude-code` | Sin resultados (no es paquete de pacman) |

Conclusión parcial: el paquete npm estaba registrado, pero el ejecutable no aparecía en el PATH.

### 3.2 Verificación decisiva

```bash
ls -la ~/.nvm/versions/node/v24.14.1/bin/claude
# → No such file or directory

ls -la ~/.nvm/versions/node/v24.14.1/lib/node_modules/@anthropic-ai/claude-code/
# → package.json, node_modules/, bin/, etc. — TODO presente
```

**El paquete completo seguía intacto; solo faltaba el symlink ejecutable en `bin/`.**

### 3.3 Causa raíz: confirmada vía `journalctl -b -1`

```
systemd-fsck[386]: /dev/mapper/vg0-lv_root: recovering journal
systemd-fsck[386]: /dev/mapper/vg0-lv_root: Clearing orphaned inode 1051711 ...
[... decenas de inodos huérfanos limpiados, también en lv_home ...]
```

El hard power-off cortó el journal de ext4 a mitad de escritura. Al arrancar, `fsck` recuperó el journal y **eliminó inodos huérfanos** — archivos en estado inconsistente (creados/modificados sin cierre correcto de su entrada de directorio). El symlink `claude` en `bin/` cayó en ese barrido: es exactamente el tipo de archivo pequeño y reciente vulnerable a esto.

**No fue un problema de configuración (`.zshrc`, PATH) — fue corrupción de filesystem por corte abrupto de energía.**

---

## 4. Solución aplicada

```bash
npm install -g @anthropic-ai/claude-code
command -v claude
```

Esto reconstruye el symlink en `bin/` sin tocar la configuración de Claude Code (sesiones, settings) que vive fuera de `node_modules`.

---

## 5. Metodología de diagnóstico (reusable)

Ante cualquier "comando no encontrado" tras un crash o corte de energía:

```
1. command -v <bin> && echo $PATH
   → ¿el PATH tiene la ruta correcta? (verificar, no asumir)

2. npm ls -g / pacman -Qs / gestor correspondiente
   → ¿el gestor de paquetes CREE que está instalado?

3. ls -la <ruta_esperada_del_binario>
   → ¿el archivo/symlink existe físicamente en disco?

4. journalctl -b -1 | grep -iE "orphan|fsck|error|remount-ro"
   → ¿hubo corrupción de filesystem en el último boot?
```

El paso 4 es el que más se omite y el que dio la respuesta real en este caso.

### Árbol de decisión usado

```
claude: command not found
        │
        ▼
¿npm ls -g muestra el paquete? ──No──> reinstalar
        │ Sí
        ▼
¿el binario existe en disco? ──No──> symlink roto/faltante → npm install -g de nuevo
        │ Sí
        ▼
¿.zshrc tiene el export del PATH? ──No──> agregar export
        │ Sí
        ▼
¿source ~/.zshrc lo resuelve? ──No──> revisar journalctl/dmesg (corrupción FS)
```

---

## 6. Medida preventiva: SysRq habilitado

Para evitar futuros cortes abruptos que generen inodos huérfanos, se configuró **Magic SysRq**:

```bash
# habilitación inmediata (root)
echo 1 > /proc/sys/kernel/sysrq

# persistencia tras reboot
echo "kernel.sysrq = 1" >> /etc/sysctl.d/99-sysctl.conf
```

El valor `1` habilita el bitmask completo (Arch trae por defecto `16`, que solo permite `sync`).

### Secuencia REISUB para futuros freezes

Ante un cuelgue similar, en vez de mantener presionado el botón de encendido, usar:

Mantener `Alt+SysRq` y presionar en orden, una tecla a la vez:

```
R → reclaim teclado (raw mode)
E → terminar procesos (SIGTERM)
I → matar procesos (SIGKILL)
S → sync de disco a memoria
U → remount de filesystems en solo-lectura
B → reboot
```

Esto ejecuta un shutdown ordenado a nivel de kernel en segundos, evitando el corte abrupto que causó la pérdida de inodos en este incidente.

---

## 7. Pendientes / no resueltos en esta sesión

- [x] Investigar causa del freeze (30-08-26): journald persistente confirmado (`/var/log/journal`, boots desde 30-06-26). Boot del incidente = boot -8 (11-08 17:xx a 22:18:23). Corte abrupto, sin target de shutdown. **Sin ningún mensaje i915/drm/hang/reset/thermal/OOM antes del corte** — última línea es un broken pipe de `cosmic-notifications` a las 22:18:23, después nada. Hipótesis original (bug i915 en transición batería crítica) **descartada por falta de evidencia**: un hang de driver i915 loguea "Resetting chip"/GPU HANG, y no aparece. Más compatible con lockup duro de sistema completo (causa aún no identificada — hw/interrupt/térmico no logueado) que con fallo aislado del driver de video.
- [x] Verificar symlinks/binarios (30-08-26): sin roturas en `~/.npm-global`, `~/.local/bin`, `~/.nvm`, `~/.claude`, `/usr/local/bin`, `/usr/lib/node_modules`, ni `node_modules/.bin` de proyectos activos en `~/Codes`. `claude` actual (`~/.nvm/versions/node/v24.14.1/bin/claude`) sano. `claude` fue la única víctima del barrido de inodos huérfanos.
- [ ] **Mitigación adoptada:** `kernel.sysrq = 1` ya activo en el sistema. Próximo freeze → usar **REISUB** (Alt+SysRq+R-E-I-S-U-B: sync + remount ro + unmount ordenado) en vez de mantener botón de encendido. Evita el corte abrupto que causó la pérdida de inodos y preserva el journal completo para diagnóstico real.

> **Nota 06-12-26:** REISUB no responde en cuelgue total (25-nov y 06-dic: kernel sin IRQ).
> La recuperación real desde 05-12 es el watchdog de runtime (`intel_oc_wdt`, 30 s,
> `RuntimeWatchdogSec=30s`): reinicio automático acotado. SysRq queda como respaldo
> para cuelgues parciales (compositor/GPU).

---

## 8. Incidente 06-12-26 22:10 — cuelgue duro #6 (transición de perfil en caliente, post-BIOS 1.43.1)

**Fecha:** 06-dic-2026 ~22:10:18 CST · **Host:** fibonacci

### 8.1 Cronología verificada

| Hora | Evento | Fuente |
|---|---|---|
| 21:13:08 | kernel `7.3.6-arch1-2` → `7.3.7-arch1-1` (pacman) | `/var/log/pacman.log` |
| 21:57:45 | apagado limpio previo al flash de BIOS | journal boot -2 |
| 22:05:16 | arranque post-BIOS 1.43.1, primer boot en 7.3.7 | journal boot -1 |
| 22:05:41 | watchdog `intel_oc_wdt` armado (30 s) | journal boot -1 |
| 22:08:11–13 | dock UGREEN enumerado (AX88179B, billboard Fresco Logic, card reader) | journal boot -1 |
| 22:08:14 | 98–100 °C, fan ~5000 RPM, perfil `performance` | `sensors` |
| 22:10:04.174 | último log persistido (ollama heartbeat) | journal boot -1 |
| 22:10:18.579 | ppd guarda `state.ini` con `Profile=power-saver` | mtime de `state.ini` |
| 22:11:13 | reboot automático (sin botón de encendido) | journal boot 0 |
| 22:11:27–29 | fsck: inodos huérfanos en `/` y `/home`; journal corrupto | journal boot 0 |

### 8.2 Qué se verificó (y cómo)

- **Corte duro total, sin log de causa.** Sin shutdown target, sin panic, sin
  OOM, sin MCE, sin error térmico, sin error de i915/DRM, sin desconexión USB.
  El journal persistido se corta 14 s antes del `state.ini`; el resto se
  perdió por el intervalo de sync de journald (5 min). El archivo activo se
  reemplazó corrupto; el rotado (`system@*.journal~`) solo llega a 22:08:13.
- **La transición de perfil terminó ANTES del cuelgue.** ppd 0.30 activa CPU
  (`intel_pstate`) → platform_profile (store síncrono en el kernel) →
  `dell_pc` → `dell_send_request` (SMM/EC) → solo después guarda `state.ini`.
  Con `state.ini` escrito a las 22:10:18.579, la EC ya había respondido: el
  cuelgue fue posterior (efecto diferido o causa distinta), no un bloqueo
  dentro del `write()`.
- **El watchdog actuó.** Reinicio automático confirmado por el usuario (no
  tocó el botón). `bootstatus=0`: el driver no vio los bits `NO_ICCSURV_STS`/
  `ICCSURV_STS` (CARDRESET) — el BIOS puede limpiarlos en POST, así que no
  es evidencia en contra. El gap (~55 s desde el `state.ini`) es compatible
  con 30 s de timeout + POST.
- **RAM, SSD y PSR descartados con evidencia:**
  - memtest86+ v9.10 oficial (sha256 verificado, USB verificado byte a byte):
    **5 pasadas, 0 errores, 8 h 33 min** a 98–100 °C — la peor condición
    térmica posible.
  - `smartctl` NVMe: PASSED, Percentage Used 8 %, Available Spare 100 %,
    Media Errors 0, 0 entradas de error. `Unsafe Shutdowns: 686` es marcador
    histórico.
  - PSR: `i915_edp_psr_status` → `No such device` pese a `has_psr=1`
    (plataforma `skl_display`): no hay encoder eDP con PSR ⇒ el panel no lo
    soporta. `i915.enable_psr=0` quedó fuera.
- **El BIOS no expone el motivo del reset.** `dmidecode -t 15` (System Event
  Log) y `-t 23` (System Reset) no presentes en este SMBIOS 3.2.1.
- **Patrón en journals archivados** (leídos con
  `journalctl --file /var/log/journal/*/system@*.journal~`): 25-nov, 01-dic,
  05-dic ×2 y 06-dic terminan mid-heartbeat con el dock enumerado en el boot;
  19-sep fue en resume sin dock. Dock = correlación, no causalidad. En ningún
  journal hay `hard lockup`/`soft lockup`/`panic`/`MCE`.
- **Víctimas colaterales del corte:** inodos huérfanos (fsck los limpió),
  `system.journal` y `~/.histfile` corrompidos (historial movido a
  `~/.histfile.corrupto`), dirty bit en `/boot` (autolimpiado). SMART del
  NVMe sigue sano; sin errores EXT4/I/O en el boot posterior.

### 8.3 Hipótesis

Principal: **transición de perfil en caliente** — `performance`→`quiet` con el
paquete a 98–100 °C, efecto diferido en EC/firmware con BIOS 1.43.1 recién
flasheado. Soporte: `quiet` en frío es estable (32+ min a 60–68 °C); el
cuelgue siguió a la transición por segundos. Confusores: kernel 7.3.7 (primer
boot), dock/DP MST, térmico (problema real pero no causa única: el memtest
aguantó 8.5 h a 98–100 °C). **Causalidad NO probada** — solo correlación
temporal fuerte.

### 8.4 Mitigación aplicada (06-12-26)

- **Wrapper de transición** `~/.local/bin/powerprofilesctl`: guarda térmica
  (solo transiciona con `x86_pkg_temp` ≤ 85 °C; espera hasta 60 s a que
  enfríe y aborta con aviso si no baja), escalonado performance↔power-saver
  vía `balanced` (5 s por paso, re-verificando temperatura), aviso si hay
  dock/monitores externos, log completo en
  `~/.local/state/powerprofile-transition.log`, `--force` salta guardas.
  Limitación: el applet de COSMIC usa D-Bus directo y no pasa por el wrapper.
- **Relearn de medidores en `refresh-system`** (Super+Shift+R): trigger
  `udevadm` de power_supply en el helper privilegiado (el método `Refresh`
  de UPower no existe en esta versión — verificado; el trigger sin root da
  `Permission denied` — verificado) + muestreo de potencia de 3 s (mediana) +
  drift de gauge ≥2 % al log.
- **Política de perfiles por evidencia:** `power-saver`/`quiet` por defecto
  hasta el mantenimiento (60–68 °C, estable); `balanced` solo en frío;
  `performance` bloqueado >85 °C por el wrapper (observado: 98–100 °C con
  pasta seca y carga 0.5).

### 8.5 Mantenimiento y pruebas post-mantenimiento

**Mantenimiento físico (realizado 12-08-26, 12:00–13:30 CST):**
- Pasta térmica Mj-tech M12 (12.4 W/mK), sin burn-in (pasta convencional).
- Ventiladores limpiados con aire comprimido.
- Pila CMOS (CR-2032) verificada: voltaje suficiente → no reemplazada.
- Resultado inmediato: pkg 38→58 °C en reposo (antes 98–100 °C con pasta seca);
  fan 3523 RPM. Timeline real reconciliado en journalctl: boot 13:52 post-mantenimiento.

**Protocolo corregido de pruebas (acordado 12-12-26; NO ejecutado aún):**
- F1 — Estrés (con dock, AC, ~15 min), criterio §8.5: pkg <85–90 °C sostenido.
  Logger anclado a `x86_pkg_temp` (no "máximo de zonas", frágil):
  ```
  /tmp/thermal-test.sh  # anclado a x86_pkg_temp + fan + perfil + MHz
  stress-ng --cpu 4 --timeout 120            # warm-up
  stress-ng --cpu 8 --cpu-method matrixprod --metrics-brief --timeout 900
  ```
  Aborto si pkg >95 °C sostenido >30 s. `stress-ng` solo mide margen térmico;
  las transiciones son el diagnóstico real del cuelgue.
- F2 — Transiciones con dock: `powerprofilesctl set performance` ↔
  `power-saver`, 3–5×, 30–60 s entre ciclos (primer uso real del wrapper →
  crea `~/.local/state/powerprofile-transition.log`).
- F3 — Transiciones sin dock (desmontar backup + desconectar dock), 3–5×.
- F4 — Overnight sin dock: tapa cerrada en `deep`, captura de drenaje.
- Criterios de pase: F1 pkg <85–90 °C los 15 min + fan rampa/bajada; F2/F3 3–5/5
  ciclos sin watchdog-reboot + perfil cambia (`platform_profile`+`scaling_governor`);
  F4 drenaje 0.55–1.05 %/h + cero reboots.
- Si reaparece sin transiciones: `i915.enable_dc=0` → `intel_idle.max_cstate=1`,
  una variable a la vez, 2–4 semanas de observación con BIOS 1.43.1 + kernel 7.3.7.
