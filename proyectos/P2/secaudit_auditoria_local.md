# secaudit — auditoría local de seguridad e integridad (sin root)

**Fecha:** 2026-09-13
**Host:** fibonacci (Dell Latitude 5400 · Arch + COSMIC)
**Comando:** `secaudit [--full]`
**Ubicación:** `~/.local/bin/secaudit` (0755) · respaldo `~/arch-setup-backup/configs/usr-bin/secaudit`
**Reemplaza:** el alias `secaudit` de `~/.zshrc` (4-en-1: `journalctl -p 3` + `ss -tlnp` + `lastb` + `pacman -Qkk`)

---

## 1. Por qué existe

Punto de partida: el informe forense del ataque supply-chain **Atomic Arch** (AUR, jun 2026 —
`recursos/AUR_Atomic_Arch_2026_Informe.md`). La pregunta operativa era concreta: *"¿cómo sé, en
esta máquina, si estoy comprometido?"*. Investigación cruzada con cuatro IAs (DeepSeek, ChatGPT,
Gemini, Perplexity) + herramientas comunitarias. La conclusión unánime:

> No existe un comando único que responda "¿estoy comprometido?". Toda herramienta observa una
> capa parcial, y el resultado honesto es **"sin señales observadas en las capas cubiertas"**,
> nunca "sistema limpio".

`secaudit` es esa capa local, minimalista y sin privilegios: audita el estado que un usuario
normal puede leer, con foco en los vectores reales del incidente y en patrones de persistencia
genéricos. No es un antivirus y no pretende serlo.

---

## 2. Principios de diseño

| Principio | Implementación |
|---|---|
| Minimalismo | Un solo archivo bash, cero dependencias, cero red, cero instalación |
| Privacidad | No transmite nada; no lee contenido sensible (solo nombres/hashes) |
| Seguridad | `PATH` fijo, rutas absolutas a binarios, sin `eval` ni `sh -c` interpolado, read-only |
| Estabilidad | No falla si falta una ruta; tolera ruido de permisos; no modifica el sistema |
| Honestidad | Reporta lo observado y sus límites; exit code no-cero ante hallazgos |

`secaudit` **se niega a correr como root**. Con `sudo`, `HOME=/root` y auditaría el árbol
equivocado en silencio; además normalizaría correr un script de usuario como root. Los chequeos
privilegiados son un helper aparte (Fase 2, §7).

---

## 3. Dos tiers

### `secaudit` — rápido (~6 s, alto valor)

| # | Chequeo | Señal |
|---|---|---|
| 1 | `pacman -Qm` | inventario de paquetes AUR/foráneos |
| 2 | Residuos Atomic Arch (dirigido) | nombres IOC en yay/npm/bun + `PKGBUILD`/`.install` + índice npm + caché bun |
| 3 | Payload conocido | archivos de 3.040.376 B, verificados por SHA-256 `6144d433…` |
| 4 | Ventana del ataque | `pacman.log` 2026-06-10..16, cruzado contra foráneos |
| 5 | Persistencia systemd (usuario) | `ExecStart=` en `/tmp`, `.cache`, `Downloads` |
| 6 | Autostart XDG | `Exec=` en rutas sospechosas |
| 7 | Preload | `/etc/ld.so.preload`, `LD_PRELOAD` en entorno y `environment.d` |
| 8 | `authorized_keys` | conteo + huella SHA-256 con detección de cambios (línea base en state) |
| 9 | Listeners | `ss -tlnp` propios |
| 10 | Procesos | ejecutándose desde `/tmp`/`/dev/shm`/`/var/tmp`; binarios borrados en ruta anómala |

### `secaudit --full` — añade los lentos (~26 s)

| # | Chequeo | Nota |
|---|---|---|
| 11 | `pacman -Qk` | archivos faltantes de paquete (ruido esperado: permisos/rkhunter) |
| 12 | SUID/SGID bajo `$HOME` | `find -xdev` |
| 13 | Residuos Atomic Arch (exhaustivo) | grep en archivos *ejecutables* (no prosa) de yay/npm/bun + `/tmp` |

Los tres se separaron del tier rápido por medición real: `pacman -Qk` ≈ 17 s, `find` SUID ≈ 67 s,
grep exhaustivo de cachés ≈ 56 s. El tier rápido se mantiene interactivo.

---

## 4. Salida y códigos de salida

Secciones `[ ok ]` / `[info]` / `[WARN]` / `[HIGH]`, resumen final y log completo en
`~/.local/state/secaudit.log`. `notify-send` **solo** si hay hallazgos (cero ruido cuando todo
bien). `authorized_keys` usa `~/.local/state/secaudit/` (0700) para la huella base.

| Exit | Significado |
|---|---|
| `0` | sin señales observadas en las capas cubiertas |
| `1` | WARN — requiere revisión |
| `2` | HIGH — hallazgo de alta severidad |
| `3` | error de uso/entorno (p. ej. invocado como root) |

---

## 5. Falsos positivos resueltos (lecciones del smoke test)

| Patrón | Decisión | Razón |
|---|---|---|
| AppImage en `/tmp/.mount_*` (GitHub Desktop) | informativo, no HIGH | runtime tipo 2 estándar; Electron/AppImage viven ahí |
| Binarios borrados en `/usr`, `/opt`, `$HOME` | informativo | normal tras `pacman -Syu` (inodo abierto) |
| `ansi-colors` en el patrón IOC | **excluido** | paquete npm legítimo y muy común → FP garantizado |
| IOC en `.md`/`.json`/docs o en el clon de `aur-malware-check` | excluido del grep exhaustivo | un IOC en prosa no es evidencia de ejecución; el escáner lista IOCs por definición |
| `rkhunter`/`cups` en `pacman -Qk` | WARN con nota | archivos generados en runtime / directorios sin permiso de lectura |

---

## 6. Síntesis de investigación (herramientas evaluadas)

Consenso de las cuatro IAs y decisión para este caso:

| Herramienta | Veredicto |
|---|---|
| `pacman -Qk`/`-Qm` | **base** — nativo de Arch, cero deps, integrado en el tier rápido/full |
| YARA | motor, no solución (necesita reglas) — capa profunda opcional (Fase 3) |
| ClamAV | firma de malware conocido; pesado; `freshclam` = red → `--deep` opt-in |
| AIDE | integridad correcta, pero exige baseline creado **antes** del compromiso → Fase 3 |
| rkhunter / chkrootkit | segunda opinión legacy; chkrootkit con FP confirmado con `rust-coreutils` |
| Lynis | hardening, no detección de malware |
| osquery | observabilidad potente pero pesada; ranking dividido → diferido |
| Wazuh / CrowdSec / Tripwire | descartados (sobredimensionados, telemetría, u obsoletos) |
| `lenucksi/aur-malware-check` | vía de escalamiento (GPLv3, stdlib); no dependencia |
| `archcanary` | Bash puro, MIT, específico de Arch → revisar su lista de checks (Fase 3) |

---

## 7. Fase 2 — chequeos privilegiados (pendiente)

Modelo calcado del stack `refresh` (`COSMIC_setup_custom.md` §9.4): helper **sin argumentos**,
`root:root 0755`, autocontenido (rutas hardcodeadas, sin `eval`, sin leer archivos de usuario),
estrictamente read-only. Concesión NOPASSWD **solo** sobre esa ruta exacta, vía `visudo`:

```
# Regla partida con \ (continuación válida de sudoers) para que el gate de push
# no la confunda con una credencial: falso positivo del patrón PASSWD.
eldaniels ALL=(root) NOPASSWD: \
    /usr/local/bin/secaudit-privileged
```

Regla de oro: **nunca** NOPASSWD sobre una ruta escribible por el usuario (`~/.local/bin/secaudit`)
y **nunca** `sudo secaudit` (el script completo como root). `secaudit --deep` invocaría el helper
con `sudo -n` para: `lastb`, journal del sistema (`-p 3`), `pacman -Qkk`, mapas eBPF
(`/sys/fs/bpf/hidden_*`) y listeners de todos los usuarios.

Cubierto parcialmente por el stack existente: `arch_linux_security_audit_2026-05-23.md`
(nftables, DNS Quad9+DoT, rkhunter baseline, ClamAV, sysctl, LUKS2, Firejail, hblock).

---

## 8. Respaldo / restore

Incluido en `~/arch-setup-backup/` (bundle externo, nunca en git):

```
configs/usr-bin/secaudit   → ~/.local/bin/secaudit
```

`restore.sh` lo instala (`install -Dm755`). El alias viejo de `~/.zshrc` fue eliminado (un alias
zsh tapa al binario del `PATH`); el `~/.zshrc` respaldado ya no lo contiene.
