# 22-11-26 — Energía / hibernación de fibonacci: logger de consumo y Fase 1

**Fecha de corte:** 2026-11-22 · **Herramienta:** sesión de voz con Claude ("Clau") → OpenCode
**Lente(s):** P2 principal × P8 (Linux/hardware) · P3 de fondo
**Estado global:** ✅ S3 overnight medido (0.88 %/h); umbral de alarma y persistencia diferidos a la campaña

> Copia en repo del handoff `~/Downloads/handoff-fibonacci-energia.md`.
> La §9 original (observaciones de perfil) se omite del repo público por privacidad; copia
> local en `~/.agents/observaciones_perfil_2026-11-22.md`.

---

## 1 · Objetivo

Que cerrar la tapa de `fibonacci` (Dell 5400, Arch Linux + COSMIC) nunca vuelva a agotar la
batería. Incidente de origen: 2026-09-15 — días en `s2idle` → batería 0 → reset de CMOS.

## 2 · Estado verificado

| Componente | Estado | Evidencia |
|---|---|---|
| `mem_sleep` | `[s2idle] deep` | `deep` disponible, nunca probado |
| `image_size` | 13 337 026 560 (12.42 GiB) | `CanHibernate = "na"` (swap 4 G < image_size y sin `resume=`) |
| Swap | `/dev/dm-2` (`lv_swap`) 4 G | UUID `edab6744-6fd1-4420-b7dc-946030e22226` |
| `cmdline` | sin `resume=` | `cat /proc/cmdline` |
| Consumo s2idle | ~0.60 W ≈ 1.3 %/h | medido 27-09 |
| `BAT0/energy_now` | **no existe** | el hook usa `charge_now × voltage_now` (23.39 Wh al 50 %) |
| AnonPages | **9.6 GiB** con 10 GiB en uso | hibernar con navegador abierto no cabe en 4 G |
| Initramfs | `systemd-hibernate-resume` presente | con hook `systemd` no hace falta hook `resume` |

Nada del plan nuevo se había ejecutado al cerrar la sesión de voz: ni test de S3, ni
hibernación, ni drop-ins.

**Smoke local 22-11 17:41:** `deep` entra y sale de S3 (81 s, `PM: suspend entry (deep)` →
`PM: suspend exit`). El delta de 81 s (0.297 Wh ≈ 13 W) **no es concluyente**: coincide con el
consumo despierto (~13.8 W) y con el salto del gauge al resumir.

**Test overnight 22→23-11:** 6 h 50 min (23:26:45 → 06:16:37), 69 → 63 %, **0.88 %/h**
(~0.41 W por carga; el W del hook 0.604 está inflado por el voltaje de endpoint). vs s2idle
1.3 %/h: ~31 % menos. Hibernate 4 G descartado con AnonPages 9.6 GiB; 16/32 G solo si se
quiere conservar la sesión.

**Cierre 23-11:** el umbral de la alarma ACPI (20/15/10) y la persistencia de `deep` quedan
**diferidos** hasta acumular muestras S3 y describir los patrones de uso diario. El hook
instalado es **solo logger** (sin alarma armada); UPower sigue en `Auto`. Pendientes en
`ToDo_global_eldaniels.md` → "CAMPAÑA DE MEDICIÓN ENERGÍA — fibonacci".

## 3 · Qué murió y por qué

| Descartado | Evidencia |
|---|---|
| Swapfile contiguo en `/home` o `/` | `e2freefrag`: max free extent `/home` = 1.97 GiB (igual antes y después de liberar 172 G); `/` = 578 MiB |
| Hibernar con swapfile bajo `/home` | `systemd-logind` corre con `ProtectHome=yes` → no ve el swapfile → falla "No such file or directory" (upstream #15354, sin fix) → fallback de tapa **silencioso** |

Limpieza de disco: cerrada (`/home` 85 % → 38 %).

## 4 · Plan mínimo aprobado (regla de complejidad mínima)

1. **Fase 1 · S3 `deep`**: activar en caliente, suspender en batería, medir drenaje vs 0.60 W
   de s2idle. Descubre quirks de resume barato.
2. **Fase 2 · Hibernate a `lv_swap` 4 G**: bajar `image_size` (~3 G), agregar
   `resume=UUID=edab6744-…` a GRUB, reboot, `systemctl hibernate` enchufado. El journal da el
   tamaño real de la imagen.
3. **Fase 3 · solo si 2 falla**: shrink offline de `/home` → `lv_swap2` 16 G (USB live, LUKS,
   `resize2fs`/`lvreduce`, mover `backupGABY`).

Si `deep` resulta estable y barato, la opción válida es **no hibernar** y quedarse en deep;
hibernar queda como respaldo para dejar el equipo días.

### Fase 1: comandos y qué hace cada uno

```bash
cat /sys/power/mem_sleep                       # solo lee: modo activo entre corchetes
echo deep | sudo tee /sys/power/mem_sleep      # escribe 'deep' con privilegios
cat /sys/power/mem_sleep                       # verifica que [deep] quedó activo
systemctl suspend                              # prueba; despertar a mano
```

- `/sys` = interfaz del kernel (no son archivos en disco).
- El cambio es **temporal**: un reinicio vuelve a `s2idle`. Es el rollback.
- Prueba en batería, sin cargador, toda la noche (lo que dure el sueño; >8 h posible), con
  trabajo guardado.
- **Red de seguridad del test largo:** cargar al 80 %, armar la alarma ACPI `BAT0/alarm` al
  20 % (1 240 800 µAh), apagar el mouse inalámbrico y desconectar dock/monitores. Si S3
  fallara y el equipo quedara despierto, el EC despierta al 20 % y UPower apaga al 10 %; no se
  llega a 0.
- **No usar `rtcwake`** para el smoke test: escribe directo a `/sys/power/state` y se salta
  los hooks de `systemd-sleep`.

## 5 · Registro automático de consumo

Pregunta de la sesión: medir el drenaje **cada vez** que se cierre la tapa durante un mes, sin
programarlo, con histórico comparable s2idle vs deep, de forma segura.

Solución: hook de `systemd-sleep`. Systemd ejecuta los scripts de
`/usr/lib/systemd/system-sleep/` con `$1 = pre|post` y `$2 = suspend|hibernate|...`. Cada
llamada anota una línea CSV.

**Seguridad:** solo lee sysfs y agrega una línea; no toca swap, discos ni firmware. Debe ser
corto y nunca fallar (systemd espera al hook antes de suspender).

**Implementación canónica en repo:**

- `proyectos/P2/bat-log.sh` — hook. Escribe `/var/log/bat-sleep.csv` con columnas
  `epoch,iso,phase,action,mem_sleep,energy_uwh,capacity,bat_status,ac`.
- `proyectos/P2/bat_analyze.py` — empareja `pre`/`post`, descarta sleeps < 10 min, muestras
  con cargador y energía negativa; reporta **W** y **%/h** por modo.

Instalación (la corre eldaniels, es `sudo`):

```bash
sudo install -m 755 proyectos/P2/bat-log.sh /usr/lib/systemd/system-sleep/bat-log.sh
```

Prueba: suspender 1 min con `systemctl suspend`, luego `cat /var/log/bat-sleep.csv`. Debe
haber una línea `pre` y una `post`. El smoke test no aparece en el analizador (filtro de
10 min); sirve para validar el hook.

## 6 · Decisiones pendientes

- [ ] **4 G vs 12–16 G de swap**: se decide con el tamaño real de imagen del journal.
  Alternativa a agrandar swap: bajar `image_size` para que el kernel descarte cachés antes de
  hibernar (la imagen solo necesita lo que está realmente en uso).
- [ ] **Delay de tapa**: 1 h vs 3 h antes de pasar de suspensión a hibernación. Sin definir.
- [ ] **RAM en uso típica**: hoy AnonPages 9.6 GiB; 4 G no alcanza con navegador abierto.
- [ ] Si `deep` es estable y gasta poco: **no hibernar**, quedarse con deep.

## 7 · Puntos a verificar antes de la Fase 2

- `lv_swap` está dentro de LUKS. `resume=` debe apuntar al dispositivo **descifrado** (UUID del
  LV: `edab6744-…`, confirmado con `lsblk -f`).
- **Corrección 22-11:** el initramfs ya contiene `systemd-hibernate-resume` (hook `systemd`);
  no hace falta añadir el hook `resume` ni regenerar con `mkinitcpio -P`.
- Primera prueba de hibernate siempre enchufado y con respaldo reciente.

## 8 · Próximo paso concreto

1. ~~Instalar el hook y el smoke test~~ ✅ 22-11 17:39/17:41.
2. ~~Test overnight~~ ✅ 22→23-11: 6 h 50 min, 0.88 %/h.
3. **Diferido:** umbral de alarma (20/15/10), persistencia de `deep` y UPower `PowerOff`
   se deciden con la campaña de muestras + patrones de uso. Mientras tanto: apagar para
   multi-día. Pendientes en ToDo.

## 9 · Datos duros

```
BAT0: charge_now 3.127 Ah, voltage_now 7.48 V, capacity 50 %, 23.39 Wh (22-11 16:xx)
BAT0: sin energy_now; charge_full 6.204 Ah; design 8.948 Ah (~68 Wh)
MemTotal 31 GiB · AnonPages 9.6 GiB · SwapTotal 4 G
lv_swap UUID edab6744-6fd1-4420-b7dc-946030e22226 (LUKS → LVM → vg0/lv_swap)
HOOKS: base systemd autodetect microcode modconf kms keyboard keymap sd-vconsole block
       sd-encrypt lvm2 filesystems fsck
initramfs: usr/lib/systemd/systemd-hibernate-resume + generator presentes
systemd-sleep solo ejecuta /usr/lib/systemd/system-sleep/ (man verificado)
Acción de hook en suspend-then-hibernate: una sola acción "suspend-then-hibernate"
```

## 10 · Destino sugerido

**Doc canónico:** `proyectos/P2/COSMIC_setup_custom.md` §10.7 j/k.
**Actualiza `perfil_maestro`:** no por ahora; la regla de complejidad mínima ya está.
**Código:** `proyectos/P2/bat-log.sh` + `proyectos/P2/bat_analyze.py`.
**Insight cross-lens:** P2 × P8 — el límite de contigüidad de ext4 y `ProtectHome` de systemd
decidieron el diseño; el estado ACPI S3 estuvo disponible desde el día uno sin evaluar.
