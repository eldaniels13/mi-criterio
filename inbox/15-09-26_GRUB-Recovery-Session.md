# Recuperación GRUB — Laptop Fibonacci (Arch Linux)
**Fecha:** 15 de septiembre de 2026  
**Usuario:** eldaniels  
**Sistema:** Dell Latitude 5400 (Kingston NV3 500GB M.2 NVMe)  
**Estado inicial:** Error `0xc0000225` — "A required device isn't connected or can't be accessed"  
**Estado final:** ✓ Restaurado 100%, cero pérdida de datos

> ⚠️ **Corregido 2026-09-16 (evidencia del journal).** La causa raíz NO fue "BIOS escribiendo NVRAM
> al morir": la laptop murió **suspendida en s2idle** y la **pila CMOS** no aguantó el 0 % → reset de
> BIOS (RAID On, Adaptive, reloj 2024). Un apagado automático al 10 % **no habría evitado** este
> incidente. Corregidos: §2.1 (particiones), §3 (causa raíz), §6.2, §7.2. Ver
> `proyectos/P2/COSMIC_setup_custom.md` §10.7.

---

## 1. Problema Inicial

Al encender la laptop después de que la batería se agotara completamente:
- Logo genérico de Dell → **Pantalla azul de recuperación Windows** (error `0xc0000225`)
- GRUB no aparecía
- SupportAssist (F12) reportaba: "All tests passed" (hardware OK)
- Causa inicial diagnosticada incorrectamente como GRUB corrupto

---

## 2. Investigación y Diagnóstico

### 2.1 Datos del sistema

**Hardware confirmado:**
```
Laptop: Dell Latitude 5400
CPU: i7-8665U (4C/8T, 1.8-4.8 GHz)
RAM: ~32GB
Storage: Kingston NV3 500GB M.2 NVMe (interno, NO externo como estaba documentado incorrectamente)
Boot: UEFI, Thunderbolt 3, USB 3.1
```

**Particionamiento (verificado 2026-09-16 con `lsblk`):**
```
nvme0n1p1: ESP (FAT32, 260MB, label SYSTEM)
nvme0n1p2: LUKS (crypto_LUKS 2)
  └─ cryptlvm (LVM container — nombre real; en la recuperación se abrió como "cryptroot")
    ├─ vg0-lv_root (ext4, 50GB)
    ├─ vg0-lv_swap (swap, 4GB)
    └─ vg0-lv_home (ext4, 422.7GB)
```

> ⚠️ **Datos corregidos 2026-09-16:** la primera versión de este doc decía root ~300GB / home ~150GB
> / swap 8GB. Lo real es root 50GB / home 422.7GB / swap 4GB. El swap de 4GB < RAM (32GB)
> **descarta hibernate** como mitigación.

**SO:** Arch Linux 7.2.2-arch1-1 + COSMIC DE

### 2.2 Diagnóstico paso a paso

#### Primera iteración (incorrecta)
- **Asunción:** NVMe externo → descartado (dato erróneo en documentación)
- **Hipótesis:** GRUB corrupto por apagón durante boot
- **Acción:** Preparar USB Arch para reparar GRUB

#### Segunda iteración (descubrimiento de root cause)
1. **Boot con USB Arch live ISO**
   - `lsblk`: solo `sda` (USB) y `loop0`, **NO `nvme0n1`**
   - `nvme list`: comando fallido ("No such file or directory")
   - Conclusión: NVMe no detectado por kernel

2. **Diagnóstico kernel:**
   ```bash
   dmesg | grep -i nvme
   # Output: "0.718631] ahci 0000:00:17.0: Found 1 remapped NVMe devices"
   ```
   - **Hallazgo crítico:** BIOS estaba en modo RAID, causando que el controlador AHCI tratara el NVMe como dispositivo SATA remapeado, no como NVMe nativo

3. **Solución:** Entrada a BIOS (F2)
   - Navegó a: **System Configuration** → **Storage**
   - Cambió: **RAID On** → **AHCI**
   - Guardó cambios
   - Reinició

4. **Verificación post-BIOS:**
   ```bash
   lsblk  # ✓ Aparece nvme0n1 con particiones p1 y p2
   ```

---

## 3. Causa Raíz

**Cadena de eventos (CORREGIDA 2026-09-16 con evidencia del journal):**
1. La laptop quedó **suspendida (s2idle)** con la tapa cerrada — último log del arranque previo:
   `2026-09-13 23:33:30 PM: suspend entry (s2idle)`, sin ninguna línea posterior.
2. Durante s2idle no corre userspace (ni UPower, ni udev, ni timers) → la batería se agotó hasta 0.
3. Batería principal a 0 → la **pila de moneda (CMOS)** no aguantó → el BIOS volvió a defaults:
   `RAID On` (default Dell), `Adaptive`, reloj a `2024-08-08` (evidencia: `PM: RTC time: 07:45:32,
   date: 2024-08-08` en el arranque del 15-sep; **único reset de RTC en ~4 meses de journal**).
4. Con `RAID On`, el controlador AHCI remapea el NVMe → el firmware no encuentra la ESP → pantalla de
   recuperación genérica.
5. **NO** hubo "BIOS escribiendo NVRAM al morir": con batería en 0 no corre nada. La corrupción de
   NVRAM descrita en la primera versión era una hipótesis sin evidencia.

**Nota:** Aunque la pantalla de error decía "Windows Recovery", la causa NO era Windows (ya no instalado). Era el firmware Dell mostrando su pantalla de fallback genérica.

**Consecuencia clave:** un apagado automático al 10 % **no habría evitado** este incidente — durante
s2idle no corre nada de userspace. El hueco real es la suspensión en batería (ver §6.2 corregido).

---

## 4. Solución Ejecutada

### 4.1 Preparación

**En laptop Windows (secundaria):**
1. Descargó ISO oficial: `archlinux-x86_64.iso` de archlinux.org
2. Descargó y ejecutó Rufus
3. Escribió ISO en USB (3.74GB) con esquema GPT y destino UEFI

**En laptop Fibonacci:**
1. Conectó USB
2. Encendió y presionó F12 → seleccionó USB en modo UEFI
3. Esperó a prompt: `root@archiso ~ #`

### 4.2 Desboqueo de LUKS

```bash
cryptsetup open /dev/nvme0n1p2 cryptroot
# Solicitó contraseña LUKS (la misma del arranque normal)
# ✓ Desbloqueado correctamente
```

**Verificación de estructura:**
```bash
lsblk -f
# Output confirmó:
# nvme0n1p1: FAT32 (ESP)
# nvme0n1p2: crypto_LUKS 2
#   └─ cryptroot: LVM_member
#     ├─ vg0-lv_root: ext4
#     ├─ vg0-lv_swap: swap
#     └─ vg0-lv_home: ext4
```

### 4.3 Montaje del sistema

```bash
mount /dev/mapper/vg0-lv_root /mnt
mount /dev/mapper/vg0-lv_home /mnt/home
mount /dev/nvme0n1p1 /mnt/boot
```

**Verificación:**
```bash
ls /mnt/boot/
# ✓ Contiene: EFI/, grub/, initramfs-linux.img, ulinux-linux
```

### 4.4 Chroot y reparación de GRUB

```bash
arch-chroot /mnt
```

**Diagnóstico EFI:**
```bash
efibootmgr -v
# Output: Datos hexadecimales corruptos (NVRAM dañada)
# Conclusión: No hay entrada UEFI de GRUB registrada, solo basura
```

**Reinstalación de GRUB:**
```bash
grub-install --target=x86_64-efi \
  --efi-directory=/boot \
  --bootloader-id=GRUB \
  --recheck
# ✓ Installation finished successfully
```

**Regeneración de configuración:**
```bash
grub-mkconfig -o /boot/grub/grub.cfg
# ✓ Detectó: Linux Arch linux
# ⚠ Warning: os-prober no ejecutado (normal, sin otros SO)
```

**Regeneración de initramfs:**
```bash
mkinitcpio -P
# ✓ Procesó initramfs-linux.img
# ✓ Hooks incluidos: encrypt, lvm2 (crítico para LUKS+LVM)
```

### 4.5 Desmontaje y reinicio

```bash
exit          # Sale del chroot
umount -R /mnt  # Desmonta todo recursivamente
reboot        # Reinicia
```

**Al reiniciar:**
- Logo Dell (normal)
- ✓ GRUB aparece con menú
- ✓ Opción "Arch Linux" disponible
- ✓ Pedido de contraseña LUKS
- ✓ Desbloqueo exitoso
- ✓ COSMIC DE carga normalmente

---

## 5. Verificación Post-Recuperación

**En el sistema restaurado:**
```bash
# Confirmó:
uname -a          # Arch Linux 7.2.2-arch1-1
whoami            # eldaniels
ls /home/eldaniels/  # ✓ Todos los archivos intactos
df -h             # Particiones montadas correctamente
```

**Estado de respaldo:**
```bash
# No hay respaldo automático configurado
# Datos en /home/eldaniels: ✓ 100% intactos (sin cambios)
```

---

## 6. Lecciones y Puntos Ciegos Identificados

### 6.1 Punto ciego: Diagnóstico inicial incompleto

**Qué asumimos:** GRUB corrupto por apagón.  
**Realidad:** BIOS mal configurado causó que el NVMe no fuera detectado como dispositivo de arranque.  
**Riesgo:** Repitiendo un diagnóstico incorrecto sin revisar BIOS primero.

### 6.2 Causa raíz: corte de energía — CORREGIDA (2026-09-16)

**Antecedente real (agosto 2026):** lockup total en batería 10-20 % → hard power-off → fsck barrió
inodos huérfanos. La hipótesis "bug del driver i915 en batería crítica" fue **descartada por falta de
evidencia** (el journal no muestra `Resetting chip`/GPU HANG); ver
`P8_Backup_Wiki/freeze_i915_fsck_incidente.md` §7.

**Causa raíz del 15-sep (corregida):** no fue "apagón durante escritura de NVRAM", sino **drenaje a 0
durante s2idle** + **pila CMOS débil** → reset de BIOS. Ver §3.

**Sin resolver (el hueco real):**
- No hay acción de userspace posible durante s2idle → el apagado automático al 10 % cubre uso activo,
  no suspensión.
- El único mecanismo que garantiza cero drenaje con la tapa cerrada es `HandleLidSwitch=poweroff`
  (drop-in de logind) — o aceptar el riesgo midiendo el drenaje primero.

### 6.3 Falta de respaldo

**Riesgo actual:** No hay respaldo de `/home/eldaniels`.  
**Escenario 1 (hoy):** SupportAssist pasó, datos recuperables via chroot.  
**Escenario 2 (próximo fallo):** Si el daño toca el filesystem LVM/LUKS, recuperación es más compleja.

---

## 7. Recomendaciones Inmediatas

### 7.1 [CRÍTICA] Implementar respaldo automático

```bash
# Crear respaldo a disco externo (USB/HD)
pacman -S rsync

# Script de respaldo:
#!/bin/bash
rsync -av --delete \
  /home/eldaniels/ \
  /media/backup/eldaniels_backup/

# Automatizar con systemd.timer (nightly a las 2am)
# Crear: /etc/systemd/system/backup.service
# Crear: /etc/systemd/system/backup.timer
# Enable: systemctl enable backup.timer
```

**Beneficio:** Si el próximo fallo daña LVM, recuperación es trivial desde backup externo.

### 7.2 [CRÍTICA] Apagado limpio por batería crítica — el mecanismo ya está instalado

**Opción correcta (verificada 2026-09-16): UPower.** Ya está en el sistema y hace exactamente esto.
`/etc/UPower/UPower.conf` (defaults de fábrica): `PercentageLow=20, PercentageCritical=5,
PercentageAction=2, CriticalPowerAction=Auto`. Sin hibernate (swap 4 GB < RAM 32 GB) → `Auto` =
**PowerOff**. Solo hay que subir los umbrales: `PercentageCritical=15`, `PercentageAction=10`. Cero
archivos nuevos.

**Opción descartada — `power-profiles-daemon.conf`:** ppd **no** tiene `battery_low_level` ni
`battery_low_action`; no gestiona acciones por batería baja. La propuesta original era inválida.

**Opción descartada — service systemd propio:** reimplementa lo que UPower ya hace; más código, más
superficie, mismo resultado.

**⚠️ Límite (el punto ciego del doc original):** esto cubre **uso activo**, no **s2idle**. El 15-sep
ocurrió suspendida. Ver §6.2.

### 7.3 [RECOMENDADO] Documentar esquema de particiones

```bash
sudo blkid -o full  # Guardar en ~/.config/system_backup/
sudo fdisk -l /dev/nvme0n1 > ~/partitions_backup.txt
sudo cryptsetup luksDump /dev/nvme0n1p2 > ~/luks_header_backup.txt
```

Útil para diagnóstico rápido en próximos problemas.

### 7.4 [RECOMENDADO] Verificar BIOS periódicamente

- Después de cada actualización de BIOS, revisar que Storage esté en **AHCI** (no RAID)
- Documentar versión actual: `sudo dmidecode | grep -i bios`

---

## 8. Archivos y Comandos Clave para Referencia Futura

### Recuperación rápida (si vuelve a pasar)

```bash
# 1. Boot desde USB Arch
# 2. Cambiar BIOS: Storage → AHCI
# 3. Reiniciar desde USB

# 4. Desbloquear
cryptsetup open /dev/nvme0n1p2 cryptroot

# 5. Montar
mount /dev/mapper/vg0-lv_root /mnt
mount /dev/mapper/vg0-lv_home /mnt/home
mount /dev/nvme0n1p1 /mnt/boot

# 6. Chroot y reparar
arch-chroot /mnt
grub-install --target=x86_64-efi --efi-directory=/boot --bootloader-id=GRUB --recheck
grub-mkconfig -o /boot/grub/grub.cfg
mkinitcpio -P
exit

# 7. Desmountar y reiniciar
umount -R /mnt
reboot
```

### Diagnóstico de problemas de boot

```bash
# Ver mensajes del kernel
journalctl -b | grep -i grub
journalctl -b | grep -i nvme
journalctl -b | grep -i efi

# Ver entradas EFI
efibootmgr -v

# Escanear LUKS
cryptsetup luksDump /dev/nvme0n1p2

# Verificar LVM
pvdisplay
vgdisplay
lvdisplay
```

---

## 9. Historial de Cambios (Arch Laptop)

| Fecha | Evento | Resolución |
|-------|--------|-----------|
| Ago 2026 | Lockup total en batería 10-20 % → hard power-off → corrupción FS | fsck + npm symlink rebuild |
| Sep 15 2026 | s2idle → batería a 0 → reset CMOS (RAID On, Adaptive, reloj 2024) → NVMe invisible | BIOS RAID→AHCI + grub-install |
| Sep 15 2026 | Falta de respaldo documentado | Pendiente: `respaldar-fibonacci` + timer |

---

## 10. Notas Adicionales

**Cambios no hechos (fuera de scope):**
- No se tocó BIOS firmware (versión 1.33.0 actual, funcional)
- No se reinstalo Arch (innecesario, solo GRUB dañado)
- No se abrió la laptop (NVMe interno confirmado)

**Documentación pendiente:**
- Actualizar `/topics/system-administration.md` con esquema de particiones real
- Crear documento de respaldo + apagado automático cuando se implemente

**Validación de recuperación:**
- ✓ Arch arranca sin errores
- ✓ COSMIC DE carga
- ✓ Usuario `eldaniels` logea correctamente
- ✓ `/home/eldaniels` accesible
- ✓ Datos sin cambios ni pérdida

---

**Documento compilado por:** Claude  
**Para:** eldaniels  
**Propósito:** Referencia futura + evitar diagnósticos erróneos en próximos incidentes  
**Validez:** Aplicable a este esquema (LUKS + LVM + Dell Latitude 5400) indefinidamente  

---

*Fin del documento.*
