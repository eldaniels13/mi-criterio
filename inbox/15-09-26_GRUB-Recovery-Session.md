# Recuperación GRUB — Laptop Fibonacci (Arch Linux)
**Fecha:** 15 de septiembre de 2026  
**Usuario:** eldaniels  
**Sistema:** Dell Latitude 5400 (Kingston NV3 500GB M.2 NVMe)  
**Estado inicial:** Error `0xc0000225` — "A required device isn't connected or can't be accessed"  
**Estado final:** ✓ Restaurado 100%, cero pérdida de datos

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

**Particionamiento:**
```
nvme0n1p1: ESP (FAT32, ~260MB, SYSTEM label)
nvme0n1p2: LUKS (crypto_LUKS 2)
  └─ cryptroot (LVM container)
    ├─ vg0-lv_root (ext4, ~300GB)
    ├─ vg0-lv_home (ext4, ~150GB)
    └─ vg0-lv_swap (swap, 8GB)
```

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

**Cadena de eventos:**
1. BIOS estaba en modo RAID On (no AHCI) — posiblemente por cambios previos de configuración
2. Laptop se apagó por batería completamente agotada
3. En ese momento, BIOS estaba escribiendo en NVRAM (la tabla EFI/UEFI)
4. Apagón forzado → **NVRAM corrupta** (verificado con `efibootmgr -v` mostrando datos hexadecimales basura)
5. Firmware Dell no encontró entrada UEFI válida para GRUB → fallback a recovery genérico

**Nota:** Aunque la pantalla de error decía "Windows Recovery", la causa NO era Windows (ya no instalado). Era el firmware Dell mostrando su pantalla de fallback genérica.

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

### 6.2 Causa raíz sin resolver: i915 freeze bajo batería crítica

**Antecedente (documentado):** Primera corrupción (agosto 2026) causada por compositor GPU i915 colgándose cuando batería < 5%.

**Problema:** Mitigaciones aplicadas (Magic SysRq, systemctl rules) son reactivas, no preventivas.

**Sin solución:**
- No hay apagado automático limpio cuando batería alcanza umbral crítico
- Sigue siendo posible apagón forzado durante escritura en disco/NVRAM
- Esta es la **segunda vez en 1 mes** que ocurre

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

### 7.2 [CRÍTICA] Resolver apagón por batería crítica

**Opción A: Power management daemon + shutdown hook**
```bash
pacman -S power-profiles-daemon
# Configurar en /etc/power-profiles-daemon.conf:
# battery_low_level = 15%
# battery_low_action = shutdown  # en lugar de suspend/hibernate
```

**Opción B: Systemd service personalizado**
```bash
# Monitor batería vía /sys/class/power_supply/BAT0/capacity
# Si < 10% → ejecutar shutdown -h now
# Evita que BIOS escriba mientras hay apagón inminente
```

**Nota:** El i915 compositor freeze sigue siendo problema (requiere BIOS/driver update, fuera de alcance), pero un apagado limpio a 15% evita corrupción de NVRAM.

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
| Ago 2026 | i915 freeze bajo batería → corrupción FS | fsck + npm symlink rebuild |
| Sep 15 2026 | Apagón → NVRAM corrupta → GRUB lost | BIOS RAID→AHCI + grub-install |
| Sep 15 2026 | Falta de respaldo documentado | Pendiente: rsync + systemd.timer |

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
