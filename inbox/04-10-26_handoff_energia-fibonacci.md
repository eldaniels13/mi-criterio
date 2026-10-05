# 04-10-26 — Energía / hibernación de fibonacci (pausa)

**Fecha de corte:** 2026-10-04 · **Herramienta:** OpenCode (deepseek-flash)
**Lente(s):** P2 principal × P8 (Linux/hardware) · P3 de fondo
**Estado global:** ❄️ pausado — reanudable tras liberar espacio en fibonacci

---

## 1 · Objetivo y motivación

**Objetivo:** cerrar el endurecimiento de energía de `fibonacci` (Dell Latitude 5400, Arch + COSMIC) e implementar/probar **suspend → hibernate tras 1 h** (diseño A: tapa → s2idle; el RTC despierta a la hora → hiberna → apagado limpio; al volver, sesión idéntica). En el camino: cerrar el USB DataTraveler y documentar hallazgos de hardware.

**Motivación — por qué:** el 15-sep una cadena evitable tumbó el equipo: días en s2idle con tapa cerrada → batería a 0 → pila de moneda **CR-2032** agotada → BIOS a defaults (`RAID On`, `Adaptive`, reloj 2024) → NVMe invisible → pantalla de recuperación. En s2idle **no corre userspace**, así que el apagado por umbral de UPower nunca disparó; sin hibernación, dejar la tapa cerrada sigue pudiendo agotar la batería.

| Driver | Detalle |
|---|---|
| Resiliencia | Evitar reproducir el reset CMOS del 15-sep |
| Autonomía | Cerrar la tapa sin riesgo de descarga profunda |

---

## 2 · Estado real verificado al cerrar

Diseñado ≠ medido: lo de abajo se midió corriendo en el sistema.

| Componente | Estado | Verificado cómo |
|---|---|---|
| UPower 20/15/10 | ✅ | `grep -E '^Percentage' /etc/UPower/UPower.conf`; `restart` 2026-09-16 21:27:53 |
| BIOS Custom 50/80 | ✅ | sysfs `charge_control_start_threshold=50` / `end_threshold=80`; batería detenida en 80 % |
| Storage = AHCI | ✅ | `lspci` SATA `[AHCI Mode]`; driver `ahci` |
| Fecha/RTC | ✅ | `timedatectl`: sincronizado por NTP |
| Drenaje s2idle | ✅ medido | 38→35 % en 2 h 21 min (27-sep 18:27→20:48) = **0.60 W** ≈ 1.3 %/h ≈ 10 %/8 h |
| USB DataTraveler | ✅ | NTFS `RESPALDO-USB`; prueba 2 GB escritura/lectura sha256 OK (~10 MB/s) |
| Swapfile contiguo | 🔴 | `/home/swapfile` = **10 extents** (`filefrag`) |
| Hueco contiguo en /home | 🔴 | `e2freefrag` → `Max. free extent` = **2 064 256 KB ≈ 1.97 GiB** |
| Espacio del VG | 🔴 | **100 % asignado** (50 + 422.7 + 4 = 476.7 G) |
| `resume=` en GRUB/cmdline | 🔴 | ausente; sin reboot desde 2026-09-28 21:36 |
| Test de hibernación | 🔴 | no ejecutado |

**Lo que NO quedó resuelto:** la hibernación no existe todavía; el swapfile de 16 GiB es inservible para ese fin (10 extents) y sigue en `/home`; el VG no tiene hueco, así que un LV swap dedicado exigiría encoger `/home` offline; no hay `resume=` ni drop-ins de logind/sleep.

---

## 3 · Archivos tocados

| Ruta | Acción | Qué cambió |
|---|---|---|
| `proyectos/P2/COSMIC_setup_custom.md` | modificado | §10.7 i) carga USB-C PD 65 W; §10.7 h) estado 27-09; §11.6 nota cross-modelo (Zorin 18.1) + CNVi 9560 |
| `recursos/ARCH_LINUX_SETUP_REFERENCE.md` | modificado | tabla hardware: TB3 JHL6340, USB-C PD 65 W, storage interno/externo, batería, kernel |
| `recursos/MEMORIA-SISTEMA-IA.md` | modificado | §9 tabla dispositivos (DataTraveler NTFS `RESPALDO-USB`) + `gnome-disks` |
| `ToDo_global_eldaniels.md` | modificado | checkpoint de energía + puntero al handoff en la cola |
| `inbox/04-10-26_handoff_energia-fibonacci.md` | creado | este documento |

(`git status --porcelain` al cerrar: solo los 3 primeros en `M`; `_index.md` NO cambió.)

**Cambios fuera del repo:** `/etc/fstab` (línea `/home/swapfile …`, a eliminar) · `/etc/default/grub` (sin tocar aún) · `/etc/UPower/UPower.conf` (20/15/10) · swapfile `/home/swapfile`.

---

## 4 · Evaluado y descartado

| Opción / intento | Veredicto | Razón |
|---|---|---|
| `fallocate -l 16G /home/swapfile` | ❌ | 11 extents (FS fragmentado) |
| `dd if=/dev/zero of=/home/swapfile bs=1M count=16384` | ❌ | 10 extents; interrumpido 2× (una por paste roto, otra por cierre de tapa/terminal) |
| `e4defrag /home/swapfile` | ❌ | sin hueco contiguo ≥13 GiB, no hay dónde consolidar |
| swapfile en `lv_root` (14 G libres) | ❌ | dejaría `/` al ~96 % |
| LV swap dedicado | ⚠️ | correcto pero exige encoger `/home` **offline** (VG 100 % asignado) |
| Hibernar sobre varios swap areas | ❌ | resume frágil (requiere el mismo set al volver) |
| Pegar bloque con línea `# …` | ❌ | zsh interactivo con `interactive_comments` off → `zsh: ==== not found` |

**Suposiciones que resultaron falsas:** "liberar espacio total basta" → lo que importa es el **hueco contiguo máximo**; con 63 G libres pero `Max. free extent` 1.97 GiB, el swapfile no se puede hacer contiguo.

---

## 5 · Decisiones tomadas

- [x] Diseño A: `suspend-then-hibernate` con `HibernateDelaySec=1h`. *Porque* evita la descarga profunda en s2idle y conserva la sesión.
- [x] La vía swapfile está muerta **con el layout actual**. *Porque* el FS no tiene un hueco contiguo ≥13 GiB.
- [ ] Park vs shrink offline — falta liberar espacio y re-medir `Max. free extent`.
- [ ] UPower `CriticalPowerAction=Hibernate` — solo tras test real de hibernación.

**Punto ciego `[!]`:** tendencia a diseñar el sistema completo (drop-ins, política) antes de validar la **factibilidad de un solo elemento** (contigüidad del swapfile). El plan por fases se topó con que la fase de swapfile no era posible en este layout.

---

## 6 · Siguientes pasos

1. [ ] Tras cerrar la cola #2 (liberar espacio), medir el hueco: `sudo e2freefrag /dev/mapper/vg0-lv_home` → leer `Max. free extent:`.
2. [ ] Si **≥ 13.5 GiB**: recrear swapfile de 13 GiB con `dd` (sin cerrar tapa/terminal), `sudo filefrag /home/swapfile` debe dar **1 extent** → `sudo mkswap /home/swapfile` + `sudo swapon /home/swapfile` + `resume=UUID=abf19510-83dd-4f05-94e4-7428dd198c2f resume_offset=<off>` en `/etc/default/grub` + `sudo grub-mkconfig -o /boot/grub/grub.cfg`.
3. [ ] Si **< 13 GiB**: plan C — encoger `/home` **offline** (USB live: LUKS → `e2fsck` → `resize2fs` → `lvreduce` → `lvcreate -L 16G -n lv_swap2 vg0` → `mkswap`), luego `fstab` + `resume=/dev/vg0/lv_swap2`.
4. [ ] Tras el reboot: verificar `/proc/cmdline`, `/sys/power/resume{,_offset}`, `swapon --show`.
5. [ ] Test real: `systemctl hibernate` (enchufado, trabajo guardado).
6. [ ] Si el test pasa: drop-in `logind` (`HandleLidSwitch=suspend-then-hibernate`, `ExternalPower`, `Docked=ignore`) + `sleep.conf.d` (`HibernateDelaySec=1h`) + UPower `CriticalPowerAction=Hibernate`.

**Bloqueadores:** hueco contiguo en `/home` (depende de la cola #2). **Riesgo mayor:** que el `dd` vuelva a interrumpirse → usar `nohup`/no cerrar la tapa, y verificar `filefrag` **antes** de `mkswap`.

---

## 7 · Regla de oro para quien retome esto

1. Lo que decide no es el espacio libre total, sino **`Max. free extent`** (`e2freefrag`).
2. Sin **1 extent** no hay hibernación: no perder tiempo con `fallocate`/`dd`/`e4defrag` si el hueco es < 13 GiB.
3. Durante el `dd`, **no cerrar la tapa ni la terminal** (s2idle lo congela; el cierre lo mata).
4. Verificar `filefrag` (= 1 extent) **antes** de `mkswap` y de tocar GRUB.

---

## 8 · Datos duros a preservar

```
Máquina: Dell Latitude 5400 · Arch + COSMIC · kernel 7.2.7-arch1-1 · RAM 31 GiB
Partición: nvme0n1p2 (476.7 G, crypto_LUKS) → cryptlvm (LUKS UUID cf17e13e-14aa-4ea5-9fe0-807d42e189ae)
LVs (VG vg0, 100 % asignado): lv_root 50G (/ = /dev/mapper/vg0-lv_root) · lv_swap 4G · lv_home 422.7G
/home ext4 UUID: abf19510-83dd-4f05-94e4-7428dd198c2f
lv_swap fstab UUID: edab6744-6fd1-4420-b7dc-946030e22226
GRUB_CMDLINE_LINUX_DEFAULT: loglevel=3 quiet rd.luks.name=cf17e13e-14aa-4ea5-9fe0-807d42e189ae=cryptlvm root=/dev/vg0/lv_root
mkinitcpio HOOKS: base systemd autodetect microcode modconf kms keyboard keymap sd-vconsole block sd-encrypt lvm2 filesystems fsck
/sys/power/image_size: 13336948736 (12.42 GiB)  · /sys/power/state: freeze mem disk
swapfile actual: /home/swapfile 17179680768 B, 10 extents, NO activo (mtime 2026-09-29 08:06:14)
e2freefrag lv_home: 110799872 bloques (4096 B), libres 21925670 (19.8 %), Max free extent 2064256 KB (~1.97 GiB), 49270 extents libres
df: / 50G (34G usados) · /home 415G (332G usados, 85 %) · /boot 256M
Batería: 68 Wh 4 celdas; energy-full 47.15 / design 68.00 = 69.3 % salud; 300 ciclos
Drenaje s2idle: /var/lib/upower/history-charge-DELL_C5GV285-68-2159.dat → 0.60 W
USB DataTraveler 57.7G: serial E0D55EA5749C19A0E9DC018C, NTFS label RESPALDO-USB (GNOME Disks 27-09, MBR)
USB-C PD: /sys/class/power_supply/ucsi-source-psy-USBC000:001 → voltage_now=20000000, current_max=3250000, usb_type=C [PD] PD_PPS (~65 W)
TB3: JHL6340 Alpine Ridge · WiFi: Intel CNVi 8086:9df0 (Wireless-AC 9560, iwlwifi)
Sin reboot desde 2026-09-28 21:36 (checks 2026-10-01 07:15 y 2026-10-04 22:23 CST)
```

---

## 9 · Destino sugerido

**Doc canónico:** `proyectos/P2/COSMIC_setup_custom.md` §10.7 (implementación de hibernación) · `recursos/ARCH_LINUX_SETUP_REFERENCE.md` · `recursos/MEMORIA-SISTEMA-IA.md` §9.
**Actualiza `perfil_maestro`:** sí — sugerir en stack/hardware: carga USB-C PD 65 W y distinción storage interno (512 GB NVMe LUKS+LVM) vs externo (Kingston NV3 500 GB USB-C). No editar sin pedir.
**Código a extraer:** no.
**Insight cross-lens:** P2 × P8 — un límite del sistema de archivos (contigüidad ext4) decidió el diseño de energía; el problema "de batería" terminó siendo "de layout de disco".
