# COSMIC Custom Setup — compacto

> **Sistema:** Arch Linux · COSMIC DE (Wayland) · máquina `fibonacci`
> **Última actualización:** 2026-09-16 — actualizar siempre que haya hallazgo nuevo
>
> **Catálogo de comandos custom (shell + `~/.local/bin`) → §13.** Es el índice canónico:
> todo comando nuevo de fibonacci se registra ahí.

---

## 1. Atajos de teclado (`~/.config/cosmic/com.system76.CosmicSettings.Shortcuts/v1/custom`)

| Combo | Acción |
|---|---|
| `Super+Tab` | Launcher |
| `Super+←` | Focus Left |
| `Super` (solo) | Workspace Overview |
| `Super+H` | Home Folder |
| `Super+S` | `cosmic-settings` |
| `Super+V` | `clip-history` — historial portapapeles c/imágenes |
| `Super+Shift+V` | `clip-history-del` — borrar entrada del historial |
| `Super+Shift+S` | `screenshot-clip` — captura región → portapapeles (usa `cosmic-screenshot`) |
| `Super+Shift+E` | `safe-eject` — desmonta/apaga USB (maneja VeraCrypt) |
| `Super+Shift+R` | `refresh-system` — refresh no-destructivo Arch+COSMIC |
| `Super+N` | `blue-light-toggle` — gammastep on/off ⚠️ **ROTO**: notifica pero no cambia la pantalla (ver §8.3) |
| `Super+Shift+D` | `theme-toggle` — dark/light COSMIC, propaga a Firefox y todo lo compatible (2026-08-07) |
| `Super+Shift+F` | `open-finanzas` — abre PlantillaFinanzas2026.xlsx, avisa si ya está abierto (2026-07-18) |
| `Super+F/J/K/L/W` | Disable (defaults COSMIC removidos) |
| `Super+Ctrl+Shift+L/J/Right/Down` | Disable |
| `Print` | Disable (reemplazado por Super+Shift+S) |

Backup del RON completo: `_backup_20260526_071155/`. Formato RON — al editar a mano, respetar
indentación 4-espacios y coma final en cada entrada.

---

## 2. Scripts custom (`~/.local/bin/`)

> Índice completo de comandos (shell + scripts + herramientas): **§13**.

| Script | Qué hace |
|---|---|
| `clip-history` / `clip-history-del` | Frontend fuzzel sobre `cliphist` (daemon vía `wl-paste --watch`) |
| `screenshot-clip` | Región interactiva, respeta destino real (Pictures/Clipboard/Documents→picker nativo). Detalle §9.5 — 2026-08-29 |
| `portal-save-file` | Invoca `SaveFile` de `org.freedesktop.portal.FileChooser` vía D-Bus (mismo diálogo que `Win+H`). Usado por `screenshot-clip` — 2026-08-29 |
| `safe-eject` | Desmonta USB, detecta y desmonta volúmenes VeraCrypt antes de power-off, picker fuzzel |
| `safe-mount` | Monta USB por **etiqueta o dispositivo** vía udisks2 (sin sudo, nunca formatea). Coincidencia flexible (exacta > dispositivo `sdb1` > subcadena `resp`/`tme`); varios/ambiguo → **picker fuzzel si hay TTY**, si no lista compacta. Simétrico de `safe-eject`; atajo de shell `mount <…>` (función zsh que delega; el resto va al `mount` real) + **completado Tab** de USBs. **Notificación minimalista solo al montar** — 2026-10-10 |
| `refresh-system` / `refresh-system-key` | Refresh seguro, dos tiers (§9.4). NO toca cosmic-comp/i915/Firefox/Spotify/Thunderbird/swap; `-key` abre cosmic-term visible — 2026-08-28 |
| `blue-light-toggle` | Toggle gammastep, estado en `$XDG_RUNTIME_DIR` (reset en reboot) |
| `battery-warn` | Notificación crítica batería ≤5% descargando, loop 60s, un solo aviso por evento |
| `micled-invert` | Invierte LED `platform::micmute` según mute real (`pactl subscribe`) |
| `hwinfo` | Snapshot compacto hardware — barras de uso RAM/disco por montaje, aviso térmico ≥85 °C; sin root (DMI vía sysfs). Detalle por DIMM sólo con `sudo` — 2026-08-06 |
| `open-finanzas` | Lanza LibreOffice sobre finanzas del repo privado, avisa si ya abierto (lock file) — 2026-07-18 |
| `theme-toggle` | Dark/light COSMIC escribiendo `is_dark`; propaga vía portal — 2026-08-07 |

---

## 3. Autostart (`~/.config/autostart/`)

- `battery-warn.desktop` · `cliphist.desktop` (daemon clipboard)
- Symlinks a apps del sistema: firefox, htop, thunderbird, spotify

## 4. systemd --user (enabled, no-default)

- `battery-alert.service` · `syncthing.service` · `p11-kit-server.socket` · `ssh-agent.socket`
- `org.freedesktop.impl.portal.desktop.cosmic.service` (portal nativo COSMIC)

## 5. Desktop entries custom (`~/.local/share/applications/`)

- `krokiet.desktop` — Czkawka duplicate finder (icono propio en `~/.local/share/icons/krokiet.png`)
- `syncthing.desktop` — abre `localhost:8384` (icono propio `syncthing.jpg`)
- `safe-eject.desktop` · `bluelight-toggle.desktop` · `claude-code-url-handler.desktop`

## 6. Clipboard stack (referencia)

`wl-copy` mantiene proceso en background (Ctrl+V inmediato) → `wl-paste --watch` alimenta
`cliphist` (historial) → `Super+V` decodifica y restaura al clipboard activo. Solo apps que
aceptan `image/png` pegan imágenes (limitación normal, no bug).

---

## 7. Hecho / en progreso / plan

**Hecho:**
- Atajos custom completos (tabla §1), scripts asociados (§2), autostart, desktop entries.
- Fix Super+Shift+S → screenshot-to-clipboard (rebind desde `System(Screenshot)` default).
- Quick-launch finanzas (Super+Shift+F, 2026-07-18).

**En progreso:** ninguno abierto actualmente.

**Plan / ideas pendientes (sin ejecutar):**
- Evaluar `wmctrl`/equivalente Wayland para foco real de ventana existente en `open-finanzas`
  (hoy solo notifica, no enfoca — limitación Wayland/COSMIC sin herramienta de foco por título).
- Documentar `com.system76.CosmicComp` y `CosmicPanel`/`Dock` si se personalizan a futuro.
- Revisar si conviene mover `refresh-system-key` a un atajo dedicado (hoy sin bind).

---

## 8. Tema, panel y límites de COSMIC — hallazgos verificados (2026-08-07)

> Todo lo de esta sección está **medido en fibonacci**, no supuesto.
> Consultar aquí antes de volver a investigar.

### 8.1 Dark/light: cómo funciona la cadena completa

```
~/.config/cosmic/com.system76.CosmicTheme.Mode/v1/is_dark   ("true" | "false", sin newline)
   │  cosmic-config lo vigila con inotify
   ▼
xdg-desktop-portal-cosmic  publica  org.freedesktop.appearance / color-scheme
   │  1 = dark · 2 = light · 0 = no preference
   ▼
Firefox, GTK, Qt (con portal), Electron…  cambian SOLOS
```

**Verificado en vivo:** escribir el archivo cambia el portal en <2 s, sin reiniciar
panel, sesión ni apps. No hay que configurar cada aplicación por separado.

```bash
# Leer el estado que ven las apps
busctl --user call org.freedesktop.portal.Desktop /org/freedesktop/portal/desktop \
  org.freedesktop.portal.Settings Read ss "org.freedesktop.appearance" "color-scheme"
# → v v u 1   (dark)
```

Backend confirmado: `/usr/share/xdg-desktop-portal/portals/` contiene `cosmic.portal` y `gtk.portal`.

**Valores de luminancia base (`.../CosmicTheme.{Dark,Light}/v1/background` → `base`):**

| Tema | base | Nota |
|---|---|---|
| Dark | 0.10588 | **NO TOCAR** — valor validado por eldaniels para fatiga visual |
| Light | 0.84314 | salto de 73 puntos respecto a dark |

**No existe transición animada.** COSMIC hace flip de config; no hay API de fundido.
Decisión (2026-08-07): se acepta el cambio brusco. No invertir tiempo aquí de nuevo.

### 8.2 [!] Límite duro: NO hay applets custom en el panel

COSMIC alpha **no permite** applets de terceros en la zona de status. Confirmado dos veces
(2026-05-26 con blue-light, 2026-08-07 con dark/light + caps lock).

Un applet real es un binario Wayland layer-shell con `X-CosmicApplet=true`; todos son
symlinks a `/usr/bin/cosmic-applets`. Un `.desktop` que apunte a un script **no se renderiza**.

Applets disponibles (los únicos posibles): `A11y · Audio · Battery · Bluetooth ·
InputSources · Minimize · Network · Notifications · Power · StatusArea · Tiling · Time · Workspaces`.

**Consecuencia práctica:** peticiones tipo *"indicador de caps lock en el panel"* o
*"toggle de tema en el panel"* **no son ejecutables hoy**. La vía soportada es
atajo de teclado + (opcional) pin en el dock. Revaluar sólo si COSMIC llega a beta/stable.

Caps lock sí es legible por script si se necesita en otro contexto:
`/sys/class/leds/input3::capslock/brightness` → `0` off, `1` on.

### 8.3 [!] `blue-light-toggle` está roto

`Super+N` lanza la notificación pero **la pantalla no cambia**. Causa probable:
`cosmic-comp` no implementa `wlr-gamma-control-unstable-v1`, que es lo que usa `gammastep`.
Candidato de reemplazo ya identificado: `wl-gammarelay-rs` (interfaz DBus).
**Pendiente, despriorizado por eldaniels (2026-08-07).** No re-diagnosticar sin pedirlo.

### 8.4 Layout del panel — índices reales

`~/.config/cosmic/com.system76.CosmicPanel.Panel/v1/plugins_wings` → `Some(([izquierda], [derecha]))`

```
izquierda: 0 Workspaces
derecha:   0 InputSources · 1 Tiling · 2 Audio · 3 Bluetooth
           4 Network · 5 Battery · 6 Notifications · 7 Power
centro (plugins_center): 0 Time
```

Recargar panel: `pkill -x cosmic-panel` — **y nada más**, cosmic-session lo relanza en 1–3 s.
Arrancarlo a mano produce panel duplicado.

### 8.5 Editar el RON de atajos sin romperlo

El archivo `…/CosmicSettings.Shortcuts/v1/custom` es RON, no JSON. Patrón seguro
(backup + inserción tras la llave de apertura, idempotente):

```python
p = "~/.config/cosmic/com.system76.CosmicSettings.Shortcuts/v1/custom"  # expandir
s = open(p).read()
entry = '''    (
        modifiers: [
            Super,
            Shift,
        ],
        key: "d",
    ): Spawn("/home/eldaniels/.local/bin/theme-toggle"),
'''
assert 'theme-toggle' not in s          # idempotencia
i = s.index('{') + 1
open(p, 'w').write(s[:i] + "\n" + entry + s[i:].lstrip('\n'))
```

**Teclas `Super+<x>` ya ocupadas** (verificar antes de asignar nuevas):
`e f h j k l n r s v w slash Tab Left` + `Shift`: `d e f r s v`.

---

## 9. Teclado y display — hallazgos verificados (2026-08-28)

> Medido en fibonacci durante un fallo real, no supuesto.

### 9.1 [!] `sudo` rechaza la contraseña correcta

**Síntoma:** agota los 3 intentos con la contraseña correcta. Intermitente, sin horario. Afecta
`tty1` (greeter/lock) **y** `pts/N` en la misma ventana → estado del compositor, no de la terminal.

**Causa (hipótesis vigente):** modificador (`Ctrl`/`Alt`/`Shift`/`Super`) queda lógicamente pegado
en COSMIC/Wayland → cada tecla llega como `Mod+tecla` y la contraseña alcanza PAM corrupta.

**Fix: `Super+Espacio`** antes de teclear. Fuerza a COSMIC a re-evaluar el estado de modificadores
y libera el pegado. Verificado 28-08.

**Descartado — no reinvestigar:**

| Descartado | Evidencia |
|---|---|
| Layout `us,latam` | La contraseña funciona igual en ambos layouts — sus caracteres coinciden. `Super+Espacio` es *también* el toggle de layout, lo que hace parecer que el layout era la causa. No lo es |
| `faillock` / bloqueo de cuenta | `faillock --user eldaniels` sin bloqueos activos; `faillock.conf` en defaults, sin `deny=` |
| Contraseña cambiada / cuenta corrupta | El mismo día autentica al primer intento en otras sesiones |
| capslock / numlock | LEDs normales durante el fallo (capslock 0, numlock 1) |

⚠️ **Nunca apagar con el botón.** Se resuelve solo: journal 06-08 mostró `sudo` recuperándose 43 min
después sin reinicio (boot 0 arrancó 08:52 y siguió activo). El apagado forzado es lo que corrompe
el FS en esta máquina — daño previo en `P8_Backup_Wiki/mft_recovery_decision.md`.
Escalado: 1) `Ctrl+Alt+F3` → autenticar en TTY, evita el compositor · 2) esperar, se limpia solo ·
3) SysRq `REISUB` si de verdad hace falta reiniciar — nunca el botón.

Historial: 06-08 primer diagnóstico · 28-08 recurrencia + fix confirmado.

### 9.2 Layout — `us,latam`, toggle `Super+Espacio`

Atajo propio de COSMIC, **no** opción xkb (`options: None` y aun así alterna). Tres archivos que
deben mantenerse coherentes:

| Archivo | Valor |
|---|---|
| `~/.config/cosmic/com.system76.CosmicComp/v1/xkb_config` | `layout: "us,latam"` ← el que COSMIC usa |
| `/etc/X11/xorg.conf.d/00-keyboard.conf` | `XkbLayout "us,latam"` |
| `/etc/vconsole.conf` | `XKBLAYOUT=us,latam` · `KEYMAP=us` (el TTY solo tiene `us`) |

### 9.3 HDMI no detectado tras conectar el cable — re-probe DRM

**Síntoma:** cable conectado después del boot, no pasa nada, `status` sigue `disconnected`.
Antes se resolvía reiniciando.

**Causa:** se perdió la interrupción HPD (hot-plug detect). Comportamiento conocido de `i915` en
puertos HDMI de laptop, sobre todo tras suspend/resume o al conectar post-boot. El cable está bien;
el kernel no se enteró.

```bash
echo detect | sudo tee /sys/class/drm/card1-HDMI-A-2/status   # 28-08: disconnected → connected 1920x1080
```

`detect` **restaura** la auto-detección (`connector->force = 0`), no es override — `on`/`off` sí lo
serían y no deben usarse. Nada persiste: sysfs se resetea en cada boot.

**Conectores reales** (Dell Latitude 5400, un solo puerto HDMI físico):

| Conector | Qué es |
|---|---|
| `card1-eDP-1` | Panel interno — **no re-sondear**, es la pantalla activa |
| `card1-HDMI-A-2` | El puerto HDMI físico |
| `card1-HDMI-A-1` | Fantasma, no existe físicamente |
| `card1-DP-1` / `DP-2` | DisplayPort vía USB-C (dock UGREEN) |

Escalado si `detect` no basta: `udevadm trigger --subsystem-match=drm --action=change` → recargar
`i915`, que exige cerrar sesión (`cosmic-comp` mantiene el device DRM abierto).

### 9.4 `refresh` — reemplaza al reboot para lo que sí se puede en caliente (2026-08-28)

Antes: `alias refresh='source ~/.zshrc && echo "Shell recargado"'`. Ahora tres piezas, porque el
scope lo obliga — `source` **debe** correr en el shell actual, un script hijo no puede recargarlo.

| Pieza | Ubicación | Permisos |
|---|---|---|
| `refresh()` función | `~/.zshrc` (reemplaza el alias) | usuario |
| `refresh-system` | `~/.local/bin/` | `0755` usuario |
| `refresh-system-privileged` | `/usr/local/bin/` | `0755 root:root` |
| `refresh-system-privileged-hard` | `/usr/local/bin/` | `0755 root:root` |

Invocación: `refresh` · `refresh --hard` · `Super+Shift+R` (ya apuntaba a `refresh-system`, hereda
todo menos la recarga de shell, irrelevante fuera de terminal).

**Seguridad — los scripts root no aceptan argumentos.** Decisión central. Dar NOPASSWD a `tee` con
patrón de ruta (`/sys/class/drm/*/status`) dejaría superficie de inyección: un argumento fabricado
puede escapar del patrón. Sin argumentos no hay nada que fabricar. Por eso son **dos binarios
separados** en vez de uno con flag `--hard`: la elección de tier ocurre del lado usuario y sudoers
nombra rutas exactas. Mismo principio que `auditar_pre_push.sh` — prevenir por arquitectura, no filtrar.

```
/etc/sudoers.d/refresh-system   (0440, validado con visudo -cf antes de instalar)
<usuario> ALL=(root) NOPASSWD:
  /usr/local/bin/refresh-system-privileged,
  /usr/local/bin/refresh-system-privileged-hard
```

⚠️ Si esos binarios quedaran escribibles por el usuario, el NOPASSWD es escalada a root trivial.
Verificar `ls -l` → `root root -rwxr-xr-x` tras cada reinstalación.

**Cobertura:**

| Capa | `refresh` | `--hard` |
|---|---|---|
| Re-probe DRM (§9.3) + `udevadm trigger` drm | ✅ | ✅ |
| `sync` → `drop_caches` → `compact_memory` | ✅ | ✅ |
| `journalctl --vacuum-size=500M` + `fstrim` (timeout 120s) | ✅ | ✅ |
| Cachés `~/.cache` (thumbnails, mesa_shader, fontconfig, pip, go-build, node-gyp) + `fc-cache` | ✅ | ✅ |
| `systemctl --user daemon-reload` | ✅ | ✅ |
| `source ~/.zshrc` | ✅ | ✅ |
| Reloj: `systemctl restart systemd-timesyncd` → resync NTP inmediato (2026-09-10) | ✅ | ✅ |
| `systemctl daemon-reexec` — re-ejecuta PID 1 sin matar nada | — | ✅ |
| Unidades en `failed` → leer lista, `reset-failed`, restart | — | ✅ |
| `udevadm control --reload` + trigger todos los subsistemas | — | ✅ |
| NetworkManager + `resolvectl flush-caches` | — | ✅ |
| Bluetooth | — | ✅ |
| Audio (pipewire/wireplumber) + `xdg-desktop-portal` | — | ✅ |

Audio fuera del tier normal a propósito: corta ~1s y Spotify a veces necesita play/pausa para
reenganchar. Suelto: `systemctl --user restart wireplumber pipewire pipewire-pulse`.

**[!] Fuera de alcance en ambos tiers** — exigen cerrar sesión o reiniciar:
recargar `i915` (`cosmic-comp` mantiene el device DRM abierto) · kernel nuevo · unbind/bind de
controladores USB (tumbaría teclado y trackpad, recuperación no garantizada).

**Notificación — solo deltas medidos, no estado actual.** Los scripts root emiten
`##DELTA key=value` por stdout; `refresh-system` los cosecha y arma el resumen. Contrato explícito
en el header de cada archivo. Si nada cambió: `Nada que reparar — sistema ya estaba limpio`.

| Delta | Medición |
|---|---|
| `pantalla recuperada: HDMI-A-2` | status por conector antes vs después del `detect` |
| `26MB RAM` | `MemAvailable` antes vs después de `drop_caches` |
| `1.5MB caché` | `du -sk` de cada dir **antes** de borrar |
| `312MB journal` | `du -sk /var/log/journal` antes vs después del vacuum |
| `143MB trim` | suma de bytes de `fstrim -av`. **No es espacio liberado** — es el rango de extents libres descartados, sale igual en cada corrida |
| `3 unidad(es) recuperada(s)` | `--hard`: unidades `failed` reiniciadas con éxito |
| `hora sincronizada (desfase -22.193ms)` | Helper root: `time_offset` = `Offset` que timesyncd midió en su último sondeo (capturado **antes** del restart); `time_synced` = resync aplicado. Ver §13.3 |

Log completo: `~/.local/state/refresh-system.log`.

**Bugs corregidos durante el desarrollo** (para no repetirlos):

| Bug | Causa |
|---|---|
| `d[journal_freed_kb]: unbound variable` | Faltaba espacio antes de `]` en `[ -n "${d[k]:-}"]`. Slip de alineación por columnas → se eliminó el padding y se extrajeron helpers `have()`/`add()` |
| Separadores salían como espacios | `IFS=' · '` — IFS es un *conjunto de caracteres*, no un separador multi-carácter; `"${parts[*]}"` une con el primero. Se concatena a mano |
| `refresh` en terminal no notificaba | El alias viejo seguía vivo en la shell y gana sobre la función. `unalias refresh; source ~/.zshrc` |

---

### 9.5 `screenshot-clip` — misplacement bug: `--save-dir` mentía en modo interactivo (2026-08-29)

> ⚠️ **Medido en COSMIC `1:1.5.0-1`. El mismo día se subió a `1:1.7.0-1` (§9.7) — re-verificar
> el contrato de stdout tras el reboot pendiente.**

**Síntoma:** `Super+Shift+S` → menú de `cosmic-screenshot` → cualquier botón (Pictures/Clipboard/
Documents) terminaba copiando al portapapeles, o marcando "cancelada" sin guardar nada.

**Causa raíz:** el script pasaba `--interactive=true --save-dir "$DIR"` (tempdir). El `--help` de
`cosmic-screenshot` dice que `--save-dir` es *"only for non-interactive"* — **falso** en el código
real: el flag se aplica con solo comprobar `is_dir()`, ignorando el modo. Mueve el archivo al
tempdir sin importar qué botón elegiste. El script después hacía `ls` sobre ese tempdir y copiaba
lo que encontraba al portapapeles siempre — por eso todo terminaba en clipboard.

**Fix:** no pasar `--save-dir`. El portal ya guarda donde el usuario eligió; el CLI imprime esa
ruta real por stdout. Contrato verificado en fuente (`pop-os/cosmic-screenshot`, `xdg-desktop-
portal-cosmic`), instalado `1:1.5.0-1`:

| Botón elegido | stdout de `cosmic-screenshot` |
|---|---|
| Clipboard | línea vacía (compositor ya copió; el CLI no toca el portapapeles) |
| Pictures | ruta real del archivo ya guardado en `~/Pictures/Screenshots/` |
| Documents | ruta real en `~/Documents/` |

**Los 3 botones están compilados en el backend del portal** (`xdg-desktop-portal-cosmic`) — no se
pueden renombrar/agregar sin parchear y recompilar ese paquete. Se descartó por *stable*.
Decisión: reusar "Documents" como disparador de "elegir ubicación" — si la ruta impresa cae bajo
`~/Documents`, el script invoca el picker nativo real (mismo backend que `Win+H`) vía
`portal-save-file` y mueve el archivo ahí; si el usuario cancela el picker, queda en `~/Documents`
como fallback.

**`portal-save-file`:** llama `org.freedesktop.portal.FileChooser.SaveFile` por D-Bus directo
(`python-gobject` + `Gio`/`GLib`), con el patrón estándar `handle_token` + señal `Response` que usan
GTK/Qt internamente. Se evaluaron alternativas y se descartaron:
- `zenity` (GTK, no el picker nativo COSMIC; además es dependencia de Steam, no algo para construir
  encima)
- `gdbus monitor` + `grep`/`awk` (parseo de texto de variant anidado, frágil con rutas con espacios)
- `libportal` (envolvería el mismo patrón, pero no está instalado ni es dependencia de nada — un
  paquete nuevo solo para esto viola *minimal*)

`python-gobject` ya es dependencia existente de `inkscape`/`input-remapper`/`python-pydbus`/etc —
cero paquetes nuevos.

---

### 9.6 Acceso al Cubot por MTP — `gvfs-mtp` (2026-08-29)

**Necesidad:** inventariar y respaldar fotos/música del Cubot KingKong 8 desde `fibonacci`.

**Síntoma inicial:** teléfono ya en *Transferencia de archivos* (MTP) y visible en `lsusb`
(`0e8d:2008 MediaTek Inc.`), pero nada aparecía en `/run/user/1000/gvfs/`.

**Causa:** sólo estaba el paquete `gvfs` base. **No había `gvfs-mtp` ni `libmtp`** — el teléfono
hablaba MTP y Linux no sabía MTP. Nada que ver con el teléfono ni con el cable.

**Fix:** `sudo pacman -S gvfs-mtp` (repo `extra`, arrastra `libmtp`). Efecto inmediato, sin
reiniciar sesión: aparece el monitor `GProxyVolumeMonitorMTP` en `gio mount -l`.

**Alternativas evaluadas y descartadas:**

| Opción | Por qué no |
|---|---|
| `jmtpfs` / `simple-mtpfs` (FUSE) | AUR → exige verificación de PKGBUILD; montaje manual cada vez |
| `adb pull` (`android-tools`) | Obliga a dejar Depuración USB activa en el teléfono — superficie permanente por un inventario |
| Modo PTP (ya en el menú del Cubot) | Necesita `gvfs-gphoto2`, mismo costo, y sólo ve fotos: perdería música y documentos |

`gvfs-mtp` gana por *minimal*: 157 KiB, se engancha al `gvfs` que ya corre, el daemon `gvfsd-mtp`
arranca sólo al conectar el teléfono y muere al desconectar (cero costo en reposo),
y `pacman -Rs` lo revierte limpio.

**Procedimiento de montaje** — el volumen aparece pero **no se auto-monta**:

```bash
# 1. Teléfono: Preferencias de USB → "Este dispositivo" + "Transferencia de archivos"
# 2. Descubrir el activation_root (contiene el serial del equipo):
gio mount -li | grep -A6 MTP        # → activation_root=mtp://CUBOT_KINGKONG_8_<SERIAL>/
# 3. Montar:
gio mount "mtp://CUBOT_KINGKONG_8_<SERIAL>/"
# 4. Queda en:
ls "/run/user/$(id -u)/gvfs/mtp:host=CUBOT_KINGKONG_8_<SERIAL>"
# 5. Al terminar:
gio mount -u "mtp://CUBOT_KINGKONG_8_<SERIAL>/"
```

`<SERIAL>` no se escribe aquí a propósito — es fingerprint del dispositivo y este repo es público.
Sale del paso 2 en cada sesión.

**[!] MTP no es un sistema de archivos real.** Sin mtimes fiables, sin operaciones atómicas, sin
`rename` seguro. Sirve para inventariar y para un `cp` de una vez.
**No usar `rsync` incremental sobre MTP** para el backup recurrente del teléfono — el diseño de esa
capa queda abierto en el plan de backups (P8).

**Dos almacenamientos** expuestos: `Almacenamiento interno compartido` y `Tarjeta SD de SanDisk`
(esta última prácticamente vacía: 13 archivos en total).

### 9.7 Upgrade completo del sistema 2026-08-29 — consecuencias abiertas

Se corrió `pacman -Syu gvfs-mtp` (no `-S`): **464 paquetes**, 2.4 GiB. El objetivo era un paquete de
157 KiB; salió un upgrade completo del sistema. Queda registrado porque dejó estado pendiente.

| Cambio | Consecuencia |
|---|---|
| Kernel `7.1.6` → `7.1.11` | **`uname -r` sigue en 7.1.6 · reboot pendiente.** Módulos nuevos no cargables hasta reiniciar. `refresh --hard` **no** cubre esto (§9.4, fuera de alcance por diseño) |
| COSMIC `1:1.5.0` → `1:1.7.0` (comp, portal, screenshot, panel, settings) | **Invalida la verificación de §9.5.** El contrato de stdout de `cosmic-screenshot` y el backend del portal se midieron en `1:1.5.0-1`. Re-verificar `screenshot-clip` y `portal-save-file` tras el reboot |
| `glibc`, `mesa`, `gcc-libs`, `nss` | Binarios viejos siguen corriendo con libs viejas en memoria hasta reiniciar |
| `tar` ya no trae `/usr/bin/backup` ni `/usr/bin/restore` | Movidos al paquete `tar-scripts`. **Verificar que ningún procedimiento del plan P8 los invoque** antes de asumir que restaura |
| `rsync` → `3.5.0` | Es la herramienta de las FASE 2/3 del plan de backups. Sin cambio de comportamiento conocido, pero la versión medida cambió |
| `python-py-cpuinfo` → `python-py-cpuinfo2` | Reemplazo automático. Revisar si algún script propio importa `cpuinfo` |

**Pendientes concretos (no ejecutados):**

```bash
# 1. Reiniciar — kernel + glibc. Nada de esto se arregla en caliente.
# 2. Revisar los .pacnew antes de que se acumulen:
#    /etc/mkinitcpio.conf.pacnew        ← ojo: hooks sd-encrypt/lvm2, ver §9.4
#    /etc/locale.gen.pacnew
#    /etc/pacman.d/mirrorlist.pacnew
#    /etc/systemd/resolved.conf.pacnew
#    /etc/tpm2-tss/fapi-profiles/P_{RSA3072SHA384,ECCP384SHA384}.json.pacnew
# 3. Permisos de /etc/ssl/private divergen del paquete:
ls -ld /etc/ssl/private     # filesystem 755 · paquete espera 700
sudo chmod 700 /etc/ssl/private
```

⚠️ `/etc/mkinitcpio.conf` es el que arma el initramfs de un disco **LUKS+LVM**. Un merge descuidado
del `.pacnew` deja la máquina sin arrancar. Comparar con `diff` y conservar los hooks actuales
(`sd-encrypt`, `lvm2`) antes de tocar nada.

⚠️ `/etc/ssl/private` en `755` es legible por cualquier usuario local. En una máquina de un solo
usuario el riesgo es bajo, pero es una divergencia real respecto al paquete — corregir.

---

## 10. Gestión térmica y energía — diagnóstico 2026-08-29

> Medido bajo carga (npm + Claude + monitores + dock), todo en vivo. Riesgo catastrófico: **cero.**
> Problemas reales: orden de preferencia.

### 10.1 Estado de batería

| Parámetro | Valor | Juicio |
|---|---|---|
| Voltaje celda | 4.196 V (8.392 / 2S) | **bajo nominal** (rango seguro: <4.4 V/celda; runaway >4.4) |
| Tasa de carga | 0.51C (3.06 A sobre 5957 mAh) | normal; Li-poly aguanta 1C |
| Corte automático | 80% | implementado, fijo en `/sys/class/power_supply/BAT0/charge_control_end_threshold` |
| Salud | 5957 / 8948 = **66.6%** | degradada (~2 años de ciclos); no peligrosa |
| Ciclos contados | 0 | BMS no reporta (Dell C5GV285 firmware, no crítico) |

**Verificación:** doble cierre (BMS celda + EC Dell) antes de cualquier sobretensión. Explosión requiere:
perforación + sobrecarga >4.4 V + corto interno. Ninguna presente.

> **Actualizado 2026-09-16 (§10.7):** el corte a 80 % ya no está activo — tras el reset CMOS la
> batería quedó en modo **Adaptive** (ignora el umbral) y carga al tope. Ver §10.7(d).

### 10.2 Térmico — el problema real

| Zona | Temp | Límite | Margen | Estado |
|---|---|---|---|---|
| CPU package | **92 °C** | 100 °C crit | 8 °C | **apretado** |
| PCH (Cannonlake) | 80 °C | — | — | alto |
| NVMe | 46.9 °C | 79.8 °C crit | bien | estable |
| Ventilador | 5985 RPM | 5300 RPM nom | **+13% sobrerrevolucionado** | manual |

**⚠️ Causa REFUTADA (2026-09-16, ver §10.7):** `pwm1_enable=1` parecía control manual, pero es un
espejo que no refleja el control real. Prueba conductual: `pwm1=255` constante y el **RPM sí subió con
la temperatura** (4686→5569 RPM al pasar 80→98 °C), con **cero writers de `pwm`** en systemd/udev/
scripts. El EC controla el ventilador de facto. **No escribir `2`** (llamada SMM al BIOS: beneficio
cero, riesgo > 0). La lectura de un atributo no significa nada — la conclusión sale del comportamiento.

Agravante: perfil en `performance` (i7-8665U es chip de 15 W). Con dock + 2 monitores + 3 almacenamientos
ese es el 92 °C.

**Throttle histórico:** package 29,135 eventos / 282 s (12h44m uptime). Normal en Cannonlake bajo
carga sostenida, no es degradación.

**Fix inmediato — NO APLICAR (refutado en §10.7):**

```bash
# echo 2 | sudo tee /sys/devices/platform/dell_smm_hwmon/hwmon/hwmon5/pwm1_enable
# Descartado: el EC ya regula por temperatura. Escribir 2 es una llamada SMM al BIOS,
# sin beneficio y con riesgo (el driver trae whitelist de modelos que se colgaban).
```

**Bajo a mediano plazo:** cambiar perfil a `balanced`:

```bash
powerprofilesctl set balanced
```

### 10.3 USB over-current — 189 eventos, 10:35:44 → 10:45:20 (resuelto)

**Qué pasó:** puertos USB3 y USB4 dispararon el switch de protección 189 veces en 10 min. Cero en últimos
5 min → ya paró.

**Causa física:** aritmética de bus USB 2 (USB3):
- RTL9210C (Kingston NV3): 896 mA
- Lector SD: 896 mA
- AX88179B (Ethernet): 184 mA
- **Total solicitado: 1976 mA** por un puerto raíz (900 mA nominal)

Si el dock UGREEN estaba corriendo **sin su ladrillo PD** (desconectado o negociación PD caída), ese
es exactamente el escenario. El overload protector cortó el riel repetidamente en loop.

**Verificación necesaria:** conectar físicamente el **UGREEN Revodok Pro 210** a su fuente PD externa
(100 W nominal) y confirmar que no enciende el loop otra vez. Si loop vuelve → hardware del dock en fallo.

### 10.4 Gestión de energía — conflicto no resuelto

| Servicio | Estado | Rol |
|---|---|---|
| `power-profiles-daemon` | **active** | autoridad principal (COSMIC usa) |
| `tlp` | enabled, servicio **inactivo** — pero hooks activos | conflicto |

TLP avisa: "Warning: CPU_ENERGY_PERF_POLICY_ON_AC/BAT is not set because power-profiles-daemon is running."

**⚠️ Corrección (2026-09-16, §10.7):** "enabled pero inactivo" es una ilusión. La regla udev
`85-tlp.rules` y el hook `system-sleep/tlp` se cargan igual y aplican runtime PM (autosuspend USB,
ahorro de wifi, PCI) al margen de ppd. Decisión: **remover** (`pacman -Rns tlp tlp-rdw`), no solo
deshabilitar — cruft con efectos reales.

**Resolución:** elegir uno. `power-profiles-daemon` integra mejor con COSMIC:

```bash
sudo systemctl disable tlp
```

---

### 10.5 Acciones en orden de prioridad (2026-08-29 — SUPERSEDED por §10.7)

> Las acciones de abajo partían de premisas luego refutadas (fan manual, tlp inactivo, corte 80 %
> fijo). Ver **§10.7** para el estado y el plan vigentes (2026-09-16).

**Inmediatas (hoy, sin reboot):**

```bash
# 1. Ventilador a automático (afecta el único riesgo real — térmico)
echo 2 | sudo tee /sys/devices/platform/dell_smm_hwmon/hwmon/hwmon5/pwm1_enable

# 2. Bajar el perfil
powerprofilesctl set balanced

# 3. Resolver gestor de energía
sudo systemctl disable tlp
```

**Antes de siguiente reboot:**

```bash
# 4. Verificar dock UGREEN físicamente conectado a su fuente PD 100W
ls -l /sys/class/power_supply/ | grep -i ucsi    # debe mostrar voltaje >0

# 5. Revisar los .pacnew del upgrade (§9.7)
```

**Después del reboot (kernel 7.1.11 + COSMIC 1.7.0):**

```bash
# 6. Re-verificar screenshot-clip y portal-save-file (§9.5 medido en 1.5.0)
Super+Shift+S → seleccionar Pictures y Documents, confirmar rutas reales
```

---

### 10.6 Comandos de diagnóstico usados (reproducible)

```bash
upower -e                              # inventario de power supplies
lsusb                                  # árbol USB completo
cat /sys/class/power_supply/BAT0/uevent # propiedades crudas batería
sensors                                # lecturas térmicas (coretemp, dell_smm, pch_cannonlake)
ls /sys/class/thermal/thermal_zone*/   # zonas térmicas
journalctl -b -p warning               # warnings desde boot
ps -eo pid,pcpu,comm --sort=-pcpu      # top CPU
cat /sys/devices/platform/dell_smm_hwmon/hwmon/hwmon5/{pwm1,pwm1_enable,fan1_input}
systemctl list-units --type=service | grep thermal
```

---

### 10.7 Re-auditoría de energía — 2026-09-16 (corrige §10.1/§10.2/§10.4/§10.5)

> Todo medido en vivo. Tres causas raíz anteriores quedaron refutadas por evidencia del journal y por
> prueba de comportamiento (ver también `inbox/15-09-26_GRUB-Recovery-Session.md`, corregido).

**a) Ventilador — falso positivo, no tocar.** `pwm1_enable=1` no implica control manual: `pwm1=255`
constante pero el RPM sube con la temperatura (4686→5569 RPM con 80→98 °C) y `grep -r pwm` en
systemd/udev/scripts no encuentra ningún writer. El EC regula solo. Escribir `2` es llamada SMM al
BIOS: cero beneficio, riesgo > 0. Cerrado.

**b) Baseline térmico real (en `balanced`, dock + 2 monitores).** `~80 °C` en reposo y **98 °C con
45 s de 4 hilos busy-loop** (crítico 100 °C). Margen de 2 °C con carga trivial → no queda palanca de
software (`powerprofilesctl get` = `balanced`). Acción real: **limpieza física + pasta térmica**
(hardware, 2019 reacondicionado). Hipótesis térmica del lockup del 11-ago: sigue sin evidencia.

**c) Reset de RTC / CMOS — causa raíz del incidente del 15-sep.** Journal completo (may→sep): **un
único reset** de RTC, en el boot del 15-sep (`PM: RTC time: 07:45:32, date: 2024-08-08`); los ~40
boots previos tenían RTC correcto. La cadena real fue: días en **s2idle** (tapa cerrada) → batería
principal a 0 → **pila de moneda** no aguantó → BIOS a defaults (`RAID On`, `Adaptive`, reloj 2024)
→ NVMe invisible → pantalla de recuperación. La hipótesis anterior ("BIOS escribiendo NVRAM al
morir") no tiene evidencia: con batería en 0 no corre nada. **Un apagado automático al 10 % NO habría
evitado el 15-sep**: en s2idle no corre userspace (ni UPower, ni udev, ni timers).

**d) Carga — Custom 50/80 aplicado y verificado. ✓ HECHO (verificado 2026-09-27).** `charge_types`
pasó de `[Adaptive]` a **Custom**: sysfs `charge_control_start_threshold=50`,
`charge_control_end_threshold=80`, y la batería se detuvo en 80 % con AC conectado (`upower -i` →
`pending-charge`, 80 %) — el umbral ya aplica. El manual Dell (Power management → *Primary Battery
Charge Configuration*) lista las opciones Adaptive (default), Standard, ExpressCharge, Primarily AC
use y Custom (start/stop); Custom requiere *Advanced Battery Charge Configuration* en disabled (lo
está). Persistencia en BIOS → se pierde con cada reset CMOS (ligado a la pila).

**e) UPower — el apagado limpio ya existe; solo el umbral era bajo. ✓ APLICADO 2026-09-16.**
`/etc/UPower/UPower.conf` estaba en defaults de fábrica: `PercentageLow=20, PercentageCritical=5,
PercentageAction=2, CriticalPowerAction=Auto`. Sin hibernate (swap 4 G < RAM 32 G) → `Auto` resuelve
a **PowerOff**. Cambiado a `PercentageCritical=15`, `PercentageAction=10` (orden Low > Critical >
Action intacto), confirmado con `grep -E '^Percentage' /etc/UPower/UPower.conf` y **`sudo systemctl restart upower`
ejecutado 2026-09-16 21:27:53** (el daemon recargó 20/15/10; journal sin errores de parseo). Cubre
uso activo, no s2idle (ver f).

**f) Suspensión en batería — drenaje medido y decisión (2026-09-27).** `logind.conf` en defaults →
**cerrar tapa = suspend (s2idle)**. `CosmicIdle`: `suspend_on_battery_time=None` (COSMIC no
auto-suspende en batería), `suspend_on_ac_time=Some(20 min)`. Único camino a s2idle-en-batería = tapa.
**Drenaje medido** (tapa cerrada, desenchufada, 27-sep 18:27→20:48): 38 % → 35 % en 2 h 21 min =
**0.60 W ≈ 1.3 %/h ≈ 10 % en 8 h** (histórico en
`/var/lib/upower/history-charge-DELL_C5GV285-68-2159.dat`). Dato clave: en s2idle **no corre
userspace** (UPower/udev/timers congelados) → el apagado al 10 % solo aplica con la laptop despierta;
el 15-sep no se habría evitado solo con el umbral. **Decisión:** suspend → hibernate tras 1 h
(systemd 262 `suspend-then-hibernate`: el RTC despierta, hiberna y apaga limpio; al volver, sesión
idéntica). Implementación y test de hibernación: pendientes (se documentan aquí al medirse).

> ⚠️ **Replanteo 2026-10-11 — ver j):** la vía swapfile quedó **muerta por contigüidad medida** (y por un blocker de `logind`); entra en evaluación **S3 `deep`** (`mem_sleep` lo ofrece) + test de hibernación al `lv_swap` de 4 G **antes** de decidir cualquier shrink.

**g) tlp — remover, no deshabilitar. ✓ HECHO 2026-09-16.** `pacman -Rns tlp tlp-rdw` ejecutado;
`pacman -Q tlp tlp-rdw iw hdparm` → los 4 "not found" (iw/hdparm eran dependencias exclusivas de tlp,
se fueron con él, no quedan huérfanos). Confirmado `ppd active`. Efecto: runtime PM USB/PCI vuelve a
defaults del kernel — vigilar Bose (la regla `99-bose` sigue) y el dock.

> ⚠️ **Corrección 2026-09-16:** la versión anterior de este párrafo listaba "perl, smartmontools"
> como huérfanos a revisar — dato fabricado, nunca aparecieron en `pacman -Qtdq` real (86 paquetes,
> ninguno relacionado a tlp; son cruft previo de otros proyectos — no tocar en esta sesión). Viola la
> regla de §2.6 (MEMORIA-SISTEMA-IA.md): verificar contra el sistema antes de escribir, no asumir.

**h) Estado (2026-09-27).** ✅ Verificado contra el sistema: BIOS **Custom 50/80** activo ·
Storage=**AHCI** (`lspci`: SATA controller [AHCI Mode], driver `ahci`) · fecha/RTC correctos (NTP
activo) · **drenaje s2idle 0.60 W**. ⏳ Pendiente hardware: limpieza + **pasta térmica** · **pila CMOS
CR-2032** (causa raíz del 15-sep) · implementar y probar el diseño de tapa (suspend→hibernate 1 h).
**Checklist BIOS post-reset CMOS:** Storage=AHCI, Custom 50/80, fecha.

**i) Carga por USB-C PD 65 W — hallazgo (2026-09-27).** fibonacci carga por el puerto USB-C:
`/sys/class/power_supply/ucsi-source-psy-USBC000:001` → `voltage_now=20000000` (20 V),
`current_max=3250000` (3.25 A), `usb_type=C [PD] PD_PPS` → contrato **PD de hasta 65 W** (consumo real
observado al cargar ≈24 W). El manual Dell solo especifica adaptadores **barril E5 65 W/90 W (19.5 V,
7.4 mm)** — **no documenta la carga USB-C**, así que este dato se verifica contra el sistema.

**Especificaciones Dell relevantes** (*Setup and Specifications*, sep-2026):
- **Batería:** 68 Wh 4-celdas (7.6 V, ExpressCharge); salud medida **69.3 %** (`energy-full` 47.15 /
  `energy-full-design` 68.00 Wh); 300 ciclos (paquete estándar); carga en apagado: estándar 4 h /
  ExpressCharge 2 h (16-45 °C); operación: carga 0-50 °C, descarga 0-60 °C; **pila botón CR-2032**.
- **Adaptador:** E5 65 W y 90 W, barril 7.4 mm, salida 19.5 V (3.34 A / 4.62 A). Sin mención de USB-C (ver i).
- **Puertos:** 3× USB-A 3.1 Gen1 · USB-C 3.1 Gen2 con DisplayPort / **Thunderbolt 3 opcional**
  (presente: JHL6340 Alpine Ridge) · HDMI 1.4b · RJ-45 GbE · microSD · microSIM.
- **BIOS Power management:** Primary Battery Charge Configuration (Adaptive/Standard/ExpressCharge/
  Primarily AC/Custom start-stop), Advanced Battery Charge Configuration (debe estar *disabled* para
  Custom), Peak Shift, Block Sleep, USB Wake Support, Wake on AC.

**j) Replanteo de hibernación — 2026-10-11 (swapfile muerto, logind y S3).**

- **Swapfile: muerto con datos.** Tras liberar ~172 G (limpieza 10-10: log de GitHub Copilot de ~149 G,
  cachés, ISO), `e2freefrag` volvió a medir **`Max. free extent` = 2 064 256 KB (1.97 GiB) en `lv_home`**
  — *idéntico* al 04-10 — y **592 352 KB (578 MiB) en `lv_root`**. El histograma lo explica: 63 % libre,
  pero **81 % de ese espacio vive en 113 extents de 1–2 G**. En ext4, borrar archivos fragmentados no
  fusiona huecos: la limpieza no puede crear el extent contiguo ≥13 G que exige `swsusp`. Regla práctica:
  el hueco máximo no lo fija el % libre, sino la historia de asignación. `fallocate`/`dd`/`e4defrag` sin objeto.
- **Blocker `logind` (verificado contra systemd v262).** `systemd-logind.service` corre con
  `ProtectHome=yes`: con un swapfile bajo `/home`, `systemctl hibernate` falla con
  *"Call to Hibernate failed: No such file or directory"* (issue upstream #15354, cerrado en 2020 sin fix).
  Peor: en `suspend-then-hibernate` disparado por tapa, el fallback es **silencioso** (queda en
  solo-suspend). El kernel acepta swapfiles contiguos; el veto es del userspace. Workarounds documentados
  (drop-in `ProtectHome=read-only`; reubicar el archivo fuera de `/home`) quedan como referencia, pero con
  el swapfile descartado no hacen falta.
- **Hallazgo S3.** `/sys/power/mem_sleep` = **`[s2idle] deep`** → S3 disponible, nunca probado (el plan
  anterior asumió s2idle). `CanHibernate` = **`na`** hoy (image_size 12.42 G > swap 4 G). Drenaje s2idle
  medido: 0.60 W (ver f).
- **Plan mínimo aprobado** (regla: *"We only add complexity when it resolves a real bottleneck"*).
  1. **Fase 1:** probar S3 `deep` en vivo (`echo deep | sudo tee /sys/power/mem_sleep`), suspender en
     batería y medir drenaje vs 0.60 W. Si va bien, persistir (`sleep.conf.d`, `MemorySleepMode=deep`).
  2. **Fase 2:** test de hibernación al **`lv_swap` de 4 G existente** — bajar `image_size` (~3 G,
     `tmpfiles.d`), añadir `resume=UUID=edab6744-6fd1-4420-b7dc-946030e22226`, reboot, `systemctl hibernate`
     (enchufado, trabajo guardado) → el journal da el tamaño real de la imagen. Cero cirugía de disco.
     Verificado 22-11: el initramfs ya trae `systemd-hibernate-resume`; con hook `systemd` **no** hace
     falta añadir el hook `resume` ni regenerar con `mkinitcpio -P`.
  3. **Fase 3 (solo si la medición lo exige):** shrink offline de `/home` (422.7 G→390 G, mínimo ~160 G) +
     `lvcreate -L 16G -n lv_swap2 vg0` + `mkswap` + `resume=UUID=…` (LV dedicado = la forma más portable:
     el UUID viaja en el volumen, sin offsets frágiles).
  4. **Política (parcial, ver l):** tapa → `suspend` (`deep`, aún runtime); multi-día →
     apagar. `suspend-then-hibernate`/UPower `Hibernate` quedan descartados mientras el swap
     sea 4 G; umbral de alarma y persistencia se deciden con la campaña de muestras.
- **Estado:** S3 overnight ✅ 22→23-11 (6 h 50 min, 69→63 %, **0.88 %/h ≈ 0.41 W**; ver l).
  Hibernate 4 G **descartado** con la carga real; 16/32 G queda como Plan C. Umbral de
  alarma y persistencia **diferidos** a la campaña.
  Detalle completo: `inbox/11-10-26_handoff_energia-fibonacci.md`.

**k) Registro automático de consumo — 2026-11-22 (instalado; resultado en l).**

Hook de `systemd-sleep` + analizador para medir cada cierre de tapa sin cronómetros manuales.
Scripts canónicos: `proyectos/P2/bat-log.sh` y `proyectos/P2/bat_analyze.py` (validados con
`bash -n`, `py_compile` y un CSV sintético; hook instalado 22-11 17:39).

- El hook lee sysfs y agrega una línea a `/var/log/bat-sleep.csv`:
  `epoch, iso, phase, action, mem_sleep, energy_uwh, capacity, bat_status, ac`.
- `BAT0` de este equipo **no expone `energy_now`**; el hook usa `charge_now × voltage_now`
  (verificado: 3.127 Ah × 7.48 V = 23.39 Wh al 50 %).
- `systemd-sleep` solo ejecuta `/usr/lib/systemd/system-sleep/` (man verificado). En
  `suspend-then-hibernate` el hook recibe una sola acción con ese nombre, no dos pares.
- El analizador empareja `pre`/`post`, descarta sleeps < 10 min, muestras con cargador y
  energía negativa; reporta W y %/h por modo.
- **Primer smoke test (22-11 17:41, deep):** entrada y salida de S3 correctas
  (`PM: suspend entry (deep)` → `PM: suspend exit`, 81 s). El delta de 81 s (0.297 Wh ≈ 13 W)
  **no es concluyente**: coincide con el consumo despierto (~13.8 W) y con el salto del gauge
  al resumir; el test overnight lo confirmó (ver l). `xhci_hcd 0000:3a:00.0: xHC error in
  resume` y `cosmic-greeter setuid failed` son **preexistentes** (11 y 31 veces en este boot,
  también en resumes s2idle), no atribuibles a `deep`.
- **Alarma ACPI:** **no armada** por ahora. El umbral (20/15/10) se decide tras la campaña
  de muestras y los patrones de uso (ver l y ToDo). La alarma solo despierta; el apagado lo
  hace UPower. Es best-effort: hay que probar que el EC despierta de S3.
- **Instalado 22-11 17:39** (`sha256 fb70e468…`), **solo logger**; sin cambios pendientes de
  instalación. Detalle: `inbox/22-11-26_handoff_energia-fibonacci.md`.

**l) Resultado del test overnight y decisión diferida — 2026-11-23.**

- **Medición:** 22-11 23:26:45 → 23-11 06:16:37 (6 h 50 min), 69 → 63 %, **0.88 %/h**.
  El `W` del hook (0.604) está inflado por el voltaje de endpoint (post-resume bajo carga,
  7.50 V vs ~7.6 V en reposo); por carga, **~0.41 W**. La línea base s2idle era 1.3 %/h
  (0.60 W): `deep` mejora ~31 %, pero no es cero.
- **Estado real al cerrar (23-11):** `mem_sleep=[deep]` en runtime (**no persistido**); hook
  instalado = **solo logger** (sin alarma ACPI; `BAT0/alarm=0`); UPower
  `CriticalPowerAction=Auto` (apaga al 10 % con userspace). Sin hibernate.
- **Decisión diferida:** el umbral de la alarma ACPI (20/15/10) y la política de apagado se
  deciden con la campaña de muestras S3 + los patrones de uso diario (sesión de voz pendiente).
  La alarma solo **despierta**; el apagado lo hace UPower. Si el EC no despierta, no sirve:
  hay que probarlo. Candidatos: 20 % conservador (más margen, pero tramo despierto 20→10 %
  con calor/drenaje en mochila); 15 % compromiso; 10 % sin margen, no recomendado.
- **Mientras tanto:** multi-día/mochila → **apagar**; no dejarla dormida días. La tapa usa
  `deep` (runtime) y el logger sigue acumulando muestras.
- **Datos:** `/var/log/bat-sleep.csv`; revisar ~23-12-26 con
  `python3 proyectos/P2/bat_analyze.py`. Usar **%/h** como métrica principal.
- **Pendientes:** ver ToDo "CAMPAÑA DE MEDICIÓN ENERGÍA — fibonacci".

**m) Guardia de batería, patrones de uso y aviso del 20 % — 2026-11-29.**

- **Hallazgo que sube la prioridad (no es teórico):** el 28-11 la tapa se cerró a las 05:12 con
  **10 %** y el equipo despertó solo a las 12:54 con **3 %** — 7 h 42 min por debajo del umbral,
  sin alarma armada. Fuente: `bat-sleep.csv` (`pre` 05:12:21 → `post` 12:54:01) cruzado con
  `history-charge` (10 → 3). Es el escenario del 15-sep materializado; no un caso de borde.
- **Por qué el guardia vive en el hook y no en UPower:** en S3 no corre userspace. En 7 días
  hubo 3 eventos ≤10 % y UPower **nunca** ejecutó una acción crítica (`Execute critical
  action` ausente en todos los boots); cada evento duró segundos. Con `PercentageAction=10` y
  `Auto` no es una garantía.
- **La alarma ACPI de batería NO despierta de S3 — probado 29-11.** Se armó `BAT0/alarm` a
  3 598 000 µAh (58 %) con la tapa cerrada y la batería cruzó 58 → 55 en 3 h 36 min **sin
  despertar**; el atributo siguió en su valor (el kernel/EC nunca lo evaluó). El único actuador
  real en S3 es el **RTC del chipset**. El botón de la alarma era una hipótesis; ahora está
  refutada con evidencia.
- **`20/10/10` es inválido:** `UPower.conf` exige orden descendente estricto; con
  `Critical == Action` hace fallback silencioso a los defaults **20/5/2**. Config válida y
  vigente: **20/15/10**; falta solo `CriticalPowerAction=PowerOff` explícito (hoy `Auto`, que
  resuelve a PowerOff porque no hay hibernate, pero no debe depender de eso).
- **Hook `bat-log.sh` v3 — "correa corta" (diseñado 29-11; pruebas pendientes):** logger
  intacto. Si la tapa se cierra con `AC online = 0` (no `status`) y `capacity ≤ 20`, `pre` arma
  `wakealarm = now + 1 h` y guarda el epoch en `/run/bat-guard.rtc`. En `post`: si la tapa sigue
  cerrada y la correa venció → `systemctl --no-block poweroff`; si la tapa sigue cerrada por
  cualquier otro motivo (despertar espurio) o se enchufó mientras dormía → re-suspende con una
  unidad transitoria (`systemctl suspend` directo no sirve: `systemd-suspend.service` sigue
  activo y el job se ignora); si la tapa se abrió → limpia el RTC y sigue normal. La correa solo
  se arma bajo el piso: desde 20 % hay 12 h hasta el 10 % a 0.83 %/h y el sueño más largo
  registrado es 7.7 h. `BAT0/alarm` eliminado del hook. Auto-descubre la batería por
  `type=Battery`. Instalación (root): `sudo install -m 755 proyectos/P2/bat-log.sh
  /usr/lib/systemd/system-sleep/bat-log.sh`.
- **Guardia despierta (`battery-alert.sh`, 29-11):** a ≤7 % no decide por `status` (un cargador
  débil reporta `Charging` con consumo neto negativo): abre una ventana de 3 min y **apaga
  limpio solo si la capacidad bajó**; plana no apaga (cargador lento) y subiendo reinicia la
  ventana. Gracia de 3 min tras el arranque (`uptime < 180`) para no entrar en bucle
  apagón → enciendes → apagón. `BAT`/`DRY_RUN`/`LOOP_S` permiten probarla con un árbol falso en
  `/tmp` sin sonar en la sesión real.
- **`battery-patterns.py`** (`proyectos/P2/`, nuevo): responde "¿cómo uso la batería?" sobre
  UPower + CSV; `bat_analyze.py` sigue siendo el de "¿cuánto gasta durmiendo?". Clasifica por
  pendiente (dormida ≤2 %/h, despierta ≥8 %/h) y las ventanas del hook mandan sobre la
  heurística. Sin dependencias duras; `--plot` usa matplotlib y cae a texto si falta.
  Semana 22–29-11: **14.8 h/día dormida · 3.7 h/día despierta · 5.2 h/día en AC**, y 3 eventos
  ≤10 %. Retención de UPower: ventana corta (~7 días / ~1000 muestras) → `--archive` para
  conservar. Extensible por registro `ANALYZERS` (contrato en el docstring).
- **Aviso del 20 % perdido al arrancar:** `cosmic-notifications` no expone `.service` de D-Bus
  (no es activable), así que `notify-send` falla si el daemon no está en el bus todavía.
  `battery-alert.sh` reintenta hasta 10×1 s (portable a otro DE). El autostart del 5 % se
  mantiene como segunda alerta.
- **Decisión cerrada (Q9):** la hibernación **sale de alcance**. El usuario prefiere apagado
  limpio antes que conservar la sesión. Se retira el Plan C (shrink de `/home` + `lv_swap2`
  16 G + `resume=`), y la recuperación barata de sesión es `tmux` + resurrect.

**n) Comportamiento de energía de fibonacci — vigente 2026-11-29.**

Tabla de lo que hace el equipo en cada situación. Todas las filas están medidas en hardware
salvo donde se indica.

| Situación | Condición exacta | Qué hace |
|---|---|---|
| Uso normal | cualquier nivel | Sin intervención |
| Tapa cerrada, con cargador | `AC online = 1` | Suspende en `deep`, sin correa |
| Tapa cerrada, batería ≥20 % | `AC=0`, `cap > 20` | Suspende en `deep`, sin correa |
| Tapa cerrada, batería <20 % | `AC=0`, `cap ≤ 20` | Suspende **+ RTC a 1 h** |
| … y vuelves antes de la hora | tapa abierta al despertar | Cancela el RTC, sigue normal |
| … y no vuelves | tapa cerrada a la hora | **Apagado limpio** (unidad transitoria) |
| Te olvidaste de apagar y enchufaste dormida | `AC=1` a la hora | Despierta, ve cargador y **vuelve a dormir** |
| Despierta con batería ≤7 % | tendencia de 3 min | Apaga si la capacidad **bajó**; plana o subiendo, espera |
| Recién arrancado | `uptime < 180 s` | Nunca apaga (solo notifica); evita el bucle |
| Nivel 20 % | — | Aviso normal |
| Nivel 10 % | — | Aviso crítico |
| Nivel 10 %, uso despierto | `CAP ≤ 10` | UPower `PowerOff` (20/15/10) |
| Tapa cerrada **con dock** | monitor externo conectado | **No suspende** (`HandleLidSwitchDocked=ignore`, default) |
| Batería ≤7 % con monitor externo | dock conectado | **Avisa, no apaga** (gauge no confiable bajo carga) |

**Evidencia de las pruebas (29-11):** RTC despierta de S3 (latencia 3–16 s tras la hora armada);
correa vencida con tapa cerrada → apagado limpio en 3 pasadas (58 %, 55 %, 52 %); volver antes →
no apaga y limpia el RTC (`bat-guard: lid=open expired=no`); enchufar con la tapa cerrada
mientras duerme → re-suspende sola a los 3 s (`post` ac=1 → `pre`). Se corrigió en el camino un
bug real: `/proc/acpi/button/lid` reporta `open` al reanudar, así que el `post` no apagaba y
`logind` re-suspendía a los 27 s; ahora la tapa se lee de `logind` (`busctl … LidClosed`) y el
apagado se encola con `systemd-run` fuera de `systemd-suspend.service`.

Resume con dock (29-11 21:59): suspender con DP-3/DP-4 conectados y despertar devuelve la imagen
**sin** `Super+Shift+R` y sin errores de `cosmic-comp`; la tecla queda como respaldo, no como
rutina.

Pendiente conocido del analizador: `battery-patterns.py` cuenta igual una descarga real y un
colapso de gauge (caso 29-11 21:34: 42→7 % a 39 W al conectar el dock). Mejora anotada en ToDo.

**[!] Límite medido: el gauge no es confiable bajo carga alta.** El 29-11, al conectar el dock
UGREEN en batería (dos DP + Ethernet + audio), el consumo saltó de 13 a **39 W** y el SoC
reportado cayó **42 % → 7 % en 90 s** (UPower: 21:33:08 → 21:34:38). La energía real perdida en
ese lapso es ~1 Wh (~2 pp): es un colapso del estimador por caída de voltaje, no un drenaje.
Consecuencia: (a) el watcher despierto podría apagar por falso positivo si se trabaja en batería
con dock y el gauge se hunde; (b) la correa de tapa no se dispara en ese escenario porque con
dock la tapa no suspende. **Implementado 29-11:** con monitor externo conectado, el hook no arma
correa (`docked()`) y el watcher solo avisa, no apaga (escenario atendido, en escritorio).

---

**Regla de mantenimiento:** cualquier hallazgo nuevo sobre config COSMIC (atajo, script, panel,
tema, systemd unit, térmica, energía) se agrega aquí — no crear archivos nuevos para esto.

---

## 11. Shell, navegador y privacidad de red (2026-08-06 / 2026-08-12)

### 11.1 zsh — fzf-tab dropdown de autocompletado

**Host:** fibonacci · Zsh 5.9.2 · Estado: ✅ funcionando (ejecutado y verificado, no solo diseñado)

Objetivo: `Tab` sobre prefijo parcial abre menú navegable con preview `tldr`/`man`, sin tocar
`zsh-autosuggestions`. Separado a propósito de `Ctrl+R` (historial): fzf-tab sólo completa
comandos del sistema, no busca en historial — el spec original asumía lo contrario y habría fallado.

**Stack final:** `zsh-autosuggestions` (ya estaba) + `zsh-syntax-highlighting` (ya estaba) +
`fzf-tab` (nuevo, `~/.zsh/fzf-tab`) + `fzf` (ya estaba) + `tealdeer`/`tldr` (nuevo) + `man`/`whatis` fallback.

**Config aplicada (`.zshrc`):**

```zsh
# Historial — prerrequisito no documentado en el spec original
HISTSIZE=100000        # RAM — DEBE ser >= SAVEHIST o zsh poda el archivo al cerrar
SAVEHIST=100000
setopt HIST_IGNORE_ALL_DUPS HIST_IGNORE_SPACE HIST_REDUCE_BLANKS SHARE_HISTORY
HISTORY_IGNORE='(*--password*|*--token*|*API_KEY*|*SECRET*|*Authorization:*)'
ZSH_AUTOSUGGEST_HISTORY_IGNORE=$HISTORY_IGNORE

# Marca visual de modo privado — comando con espacio inicial = línea en magenta = no entra a historial
autoload -Uz add-zle-hook-widget
_private_mode_indicator() {
  [[ $BUFFER == ' '* ]] && region_highlight+=("0 ${#BUFFER} fg=magenta,bold")
}
add-zle-hook-widget zle-line-pre-redraw _private_mode_indicator

# fzf-tab — ORDEN: después de compinit, ANTES de autosuggestions/syntax-highlighting
zstyle ':completion:*:descriptions' format '[%d]'
zstyle ':completion:*' list-colors ${(s.:.)LS_COLORS}
zstyle ':completion:*' menu no                      # OBLIGATORIO en versiones actuales
zstyle ':completion:*:git-checkout:*' sort false
source ~/.zsh/fzf-tab/fzf-tab.plugin.zsh
zstyle ':fzf-tab:complete:(-command-|-parameter-|-brace-parameter-):*' \
  fzf-preview '(tldr --color always $word 2>/dev/null || man $word 2>/dev/null || whatis $word 2>/dev/null) | head -200'
zstyle ':fzf-tab:complete:cd:*' fzf-preview 'ls --color=always $realpath'
zstyle ':fzf-tab:*' fzf-bindings 'ctrl-j:down,ctrl-k:up'
zstyle ':fzf-tab:*' switch-group '<' '>'
zstyle ':fzf-tab:*' fzf-flags --height=60% --layout=reverse --border --preview-window='right:55%:wrap'

source /usr/share/fzf/key-bindings.zsh
# NO cargar /usr/share/fzf/completion.zsh — le roba ^I a fzf-tab (ver error #5 abajo)
```

**Keybindings:** `Tab` abre menú · `Ctrl+J`/`Ctrl+K` o ↑↓ navega · `<`/`>` cambia grupo ·
`Ctrl+Space` multi-selección · `/` completado continuo · `Esc` cancela · `Ctrl+R` fuzzy historial ·
`Ctrl+T`/`Alt+C` archivos/directorio.

**6 errores del spec original — corregidos tras ejecución (lección: verificable antes de escribir, no después):**

1. **Orden de carga invertido** — README oficial: fzf-tab debe cargar *después* de `compinit` pero *antes* de plugins que envuelvan widgets (autosuggestions/syntax-highlighting). El spec lo invertía.
2. **Faltaba `zstyle ':completion:*' menu no`** — obligatorio en versiones actuales o el menú nativo interfiere.
3. **"Historial primero" no es función de fzf-tab** — el spec pedía `group-order history-words commands`; fzf-tab sólo muestra resultados del sistema de completado. `Ctrl+R` es la herramienta correcta para esto.
4. **Diagnóstico incompleto → 2 suposiciones falsas** — `man` se asumió preinstalado (no lo estaba); el grep de diagnóstico no incluía `syntax-highlighting`, así que se dio por ausente un plugin ya cargado en línea 23 del `.zshrc`, y se propuso `zle -N zle-line-pre-redraw` que habría **sobrescrito el hook y roto el coloreado de sintaxis**. Corrección: encadenar con `add-zle-hook-widget` + `region_highlight+=()`, nunca `zle -N` directo.
5. **Conflicto `^I`** — `source /usr/share/fzf/completion.zsh` enlaza `^I` a `fzf-completion` y le roba el Tab a fzf-tab. Detectar con `bindkey "^I"`. Se eliminó el binding de fzf.
6. **Preview sin `wrap`** — fzf corta líneas largas del preview en vez de envolverlas; requiere `--preview-window='...:wrap'` explícito.

**Verificación:**
```zsh
bindkey "^I"    # → fzf-tab-complete (NO fzf-completion)
bindkey "^R"    # → fzf-history-widget
zle -l | grep pre-redraw   # → _zsh_highlight__zle-line-pre-redraw Y zle-line-pre-redraw, ambos vivos
```

**Errores de ejecución (no del spec) — para el registro:** `HISTSIZE=100` con `SAVEHIST=99999` habría podado el historial al cerrar (palanca equivocada: `HISTSIZE` es buffer RAM, la exposición se controla con `HIST_IGNORE_SPACE`+`HISTORY_IGNORE`, no con el tamaño) · comandos ya ejecutados en otra terminal reportados como "fallo" (`pacman -Rns` → `target not found`, verificar `/var/log/pacman.log` antes de repetir) · caché de pacman nunca podada, 17 GB / 9013 archivos, `/` al 98% bloqueó una instalación.

**Pendiente:** `build-fzf-tab-module` (módulo binario) si el coloreado se siente lento. Si se instala `fast-syntax-highlighting` o `zsh-autocomplete` en el futuro: revisar conflicto de `zle-line-pre-redraw` y `^I` **antes** de instalar.

### 11.2 Navegador — Chrome vs Firefox vs Chromium

**Problema:** links de unsubscribe de email (SendGrid, CleverTap) no cargan con Firefox en modo privacidad máxima (`privacy.resistFingerprinting=true`) — detección antibot: JS+telemetría = "navegador normal", JS ausente+resistFingerprinting = "bot/privacidad-first". No es incompatibilidad técnica, es fingerprinting defensivo del lado del servicio.

**Descartado:** `google-chrome` vía AUR — binario precompilado con telemetría integrada, contradice copyleft/soberanía declarados.

**Decisión:** perfil Firefox dual — `firefox-compat` (perfil "compatibility", sin `resistFingerprinting`, para sitios que lo requieren) vs perfil default (privacidad máxima, uso diario). Fallback si dual-mode falla: `chromium-bin` (pacman oficial, no Google, sin compilación). Ungoogled-Chromium (AUR, 1-2h compilación) descartado por ahora — innecesario si dual-mode funciona.

```zsh
alias firefox-compat='firefox -P compatibility --new-instance'
```

### 11.3 Causa raíz real del bloqueo de unsubscribe: firejail, no el navegador

Diagnóstico llevó por un camino más largo de lo necesario: se descartaron en orden VPN/proxy activo (`ip route`, `env | grep proxy` — vacíos), Mozilla VPN (no instalado), hasta llegar a la causa real.

**Causa raíz confirmada: `firejail` rompe el estado de sesión.** El link de CleverTap se ejecutaba como `firejail /usr/bin/firefox -P compatibility --new-instance`, que intercepta cookies de sesión necesarias para el flujo de unsubscribe, modifica el user-agent implícitamente, y genera ruido de AppArmor ("Cannot confine the application"). uBlock Origin activo era sospechoso secundario (no confirmado como bloqueante).

**Aprendizaje:** AppArmor/SELinux ya sandboxean COSMIC a nivel de sistema; firejail encima es redundancia que rompe flujos normales de navegación en hardware ULV, sin beneficio claro (Firefox es un binario de confianza, firejail tiene sentido para binarios *untrusted*).

```zsh
alias firefox-compat='firefox -P compatibility --new-instance'                    # sin firejail, para unsubscribe/flujos de sesión
alias firefox-private='firejail firefox -P default --new-instance'                # con firejail, para navegación general
```

### 11.4 hBlock bloqueando unsubscribe real de CleverTap — resuelto con allowlist temporal

**Causo raíz distinta de 11.3, mismo síntoma (error genérico "no pudimos recuperar tu email"):** hBlock 3.5.1 tenía 4 dominios CleverTap bloqueados a nivel `/etc/hosts` (444,284 líneas): `clevertap-prod.com`, `eu1.clevertap-prod.com`, `static.clevertap.com`, `clevertapsendgrid.branch.rocks`. Descartado: interferencia de Firefox/addons (bloqueo es a nivel OS/DNS, no navegador), VPN/proxy (nada corriendo), Mozilla VPN "IP Protection" (no instalado).

**Solución ejecutada:**
```bash
cat > /tmp/clevertap-allowlist.txt <<EOF
clevertap-prod.com
eu1.clevertap-prod.com
static.clevertap.com
clevertapsendgrid.branch.rocks
EOF
sudo hblock -A /tmp/clevertap-allowlist.txt   # 456054 dominios bloqueados (4 excepciones)
# ... unsubscribe completado en el navegador ...
sudo hblock                                    # restaura bloqueo completo, 456058 dominios
```
Sin cambios permanentes al sistema. Si hBlock se actualiza, CleverTap vuelve a bloquearse a menos que se repita la allowlist temporal — no hay excepción persistente configurada (decisión: no la hay, se repite manualmente si vuelve a hacer falta).

### 11.5 Decisión final: sin VPN

Análisis comparativo de VPN conservado en `proyectos/P2/arch_linux_security_audit_2026-05-23.md` §VPN (fuente original: `inbox/23-05-26_vpn-privacidad-y-seguridad-linux.md` — Surfshark salió favorito por balance precio/Linux/privacidad, mayo 2026). **Decisión posterior (agosto 2026, no reabrir): NO usar VPN.** `ip route` sin interfaces tunnel (tun/wg/ppp), `which mozillavpn` → not found, ningún proceso VPN activo — confirmado en las sesiones de troubleshooting de red de agosto. El caso de uso que motivó el análisis de mayo (redes públicas, movilidad) no se materializó en necesidad operativa real.

### 11.6 WiFi no asocia en router móvil ajeno — incidente cerrado por workaround (2026-09-24)

**Síntoma:** `wlo1` no conecta a un router móvil 4G (WPA2-PSK) aunque un Android sí entra a la
misma red. NetworkManager agota 90 s → `no-secrets` / `Timeout expired` tras aceptar la contraseña.

**Punto de falla (regla general):** el log real es `journalctl -u wpa_supplicant -f` — la unidad
activa es `wpa_supplicant.service`, no la templated `wpa_supplicant@wlo1.service` (puede estar
`dead`). El intento muere en **`associate`**, antes de cualquier 4-way handshake (nunca aparece
`WRONG_KEY`): rechazo de asociación **802.11** a nivel de capa de enlace / lado del AP, no
credenciales ni cifrado.

```
wlo1: SME: Trying to authenticate with <BSSID> (SSID='<SSID>' freq=2432 MHz)
wlo1: Trying to associate with <BSSID> ...
wlo1: CTRL-EVENT-SSID-TEMP-DISABLED ... reason=CONN_FAILED
```

Diagnóstico reproducible:

```bash
systemctl status wpa_supplicant.service
journalctl -u wpa_supplicant -f &      # en paralelo:
nmcli connection up "<SSID>" --ask
```

**Descartado con evidencia (no reabrir):** contraseña (verificada carácter por carácter), keyring
(`gnome-keyring-daemon.service` no existe: COSMIC usa el portal), `cloned-mac-address permanent`,
WPA3/SAE/PMF (scan: WPA2-PSK CCMP+TKIP, `pmf=0`), banda (2.4GHz: 2432 MHz canal 5 y 2452 MHz
canal 9; 5GHz descartado), reg domain (el journal ya emite `REGDOM-CHANGE … alpha2=MX`; se evaluó
`sudo iw reg set MX`, innecesario), **límite de clientes** (>10 dispositivos en la red). El bug de
§9.1 (`sudo rechaza` la contraseña correcta) **no aplica** — el fallo es de asociación, no de tecleo.

**Hipótesis única restante:** filtro MAC (whitelist) del router. **No verificable sin el panel.**

**Descartado — entrar/modificar el panel del router:** `http://192.168.1.1/` responde, pero pide
una contraseña de admin que no se tiene (no es `admin`/`admin123` ni la del WiFi) y **la red es
privada de un tercero de confianza**: no se toca configuración ajena. Incidente cerrado por
practicidad.

**Workaround ejecutado:** compartir internet del Cubot por **USB-C ↔ USB-C** ("Uso de red
compartido por USB") → aparece como `enp0s20f0u1` / `Wired connection 2`. Internet inmediato, sin
tocar el router.

**Truco reutilizable — alcanzar el LAN del router desde la laptop vía tethering:** el teléfono
hace NAT hacia su upstream, así que el panel es alcanzable aunque la laptop no logre asociarse:

```bash
curl -s -o /dev/null -w "%{http_code}\n" http://192.168.1.1/    # → 200
```

**Registro histórico (router TCL/JRD, no retomado):** panel = SPA Vue; API JSON-RPC en
`/jrd/webapi` (acciones `Login`, `GetMacFilterSettings`, …), cookie de sesión `t`, header estático
`_TclRequestVerificationKey`. El análisis de login quedó incompleto — alternativa descartada.

**[!] Privacidad:** SSID, BSSID, MACs, contraseñas y tokens omitidos a propósito — repo público
(mismo criterio que §9.6). Referencia muerta del handoff: `topics/system-administration.md`
(memoria no versionada, inexistente en el repo).

**[!] Actualización 2026-09-27 (reporte de eldaniels):** el mismo síntoma de no-asociación se
reprodujo en **otra laptop Linux (Zorin 18.1)** sobre una red ajena → apunta a interacción
**AP/router móvil ↔ Linux ↔ tarjeta de red**, no específico de fibonacci. Tarjeta de fibonacci:
**Intel CNVi `8086:9df0`** (Wireless-AC 9560, driver `iwlwifi`). El incidente no se reabre; queda como
evidencia de que no era configuración local de fibonacci.

---

## 12. DeepCode CLI — instalación global npm (2026-09-05)

> Fuente: `https://github.com/lessweb/deepcode-cli` · v0.3.1 (commit `008a15d`)
> Ubicación: `~/deepcode-cli` (home, **fuera del repo** — nada de esto se versiona aquí)
> ⚠️ **No confundir con OpenCode** (la herramienta decidida en D7, `pacman -S opencode`). DeepCode es
> otra CLI de codificación agéntica (lessweb/vegamo, orientada a DeepSeek), probada en paralelo.

### 12.1 Pasos ejecutados y resultados medidos

| Paso | Resultado |
|---|---|
| `git clone` + `npm install` | 535 paquetes; el hook `prepare` corre `husky` + build + bundle solo; **audit: 5 vulns (1 moderate, 4 high) sin arreglar** — `npm audit fix` no ejecutado |
| `npm test` | 3 workspaces. **cli: 320/322** — los 2 fallos son `buildPluginRateLimitHintText` (`exit-summary.test.ts:148,160`): el test compara strings **sin strip de ANSI** → bug cosmético del test, la función produce output válido. core: 346 pass / 0 fail / 1 skip. vscode: 57/57 |
| `npm run build` | tsc core → rewrite imports ESM → esbuild → `packages/cli/dist/cli.js` + assets |
| `npm link` | binario `deepcode` global en PATH |
| `npm run build:vscode` | produce `packages/vscode-ide-companion/deepcode-vscode-0.3.1.vsix` (2.3 MB, 44 archivos) — este workspace con 0 vulns |

### 12.2 Gotchas medidos (zsh)

- `zsh: command not found: #` — comentarios `#` pegados de un README **no son comentarios** en zsh
  (`interactive_comments` off). Quitar las líneas `#` antes de pegar bloques de comandos.
- Warning `DEP0190` (child process con `shell: true`) — benigno, viene del repo, no de la máquina.
- `npm install` ensucia `package-lock.json` (versión raíz `0.2.1` → `0.3.1`): el lockfile commiteado por
  upstream está desincronizado con su propio `package.json` — bug de lessweb. `git restore
  package-lock.json` limpia el clon; el diff reaparece en cada `npm install`.

### 12.3 Configuración — vive fuera del repo (público, nunca commitear)

```
~/.deepcode/settings.json       # API key, modelo, base URL (user-level)
./.deepcode/settings.json       # proyecto
~/.deepcode/skills/*/SKILL.md   # skills nativos
~/.agents/skills/*/SKILL.md     # skills interoperables ← misma ruta que ya usa mi-criterio/
```

⚠️ `settings.json` contiene la API key. No existe en `mi-criterio/` y no debe existir jamás —
mismo trato que los datos de finanzas (repo privado) y Tuya.

### 12.4 Uso rápido (referencia viva: `deepcode --help`)

```bash
deepcode                          # TUI interactivo en el dir actual
deepcode -p "<prompt>"            # TUI + prompt inicial
deepcode -x -p "<prompt>"         # no interactivo (requiere --prompt)
deepcode -r [id] / -f [id] / -l   # resume / fork / última sesión del proyecto
cat error.log | deepcode -x -p "Explain this error"   # stdin como contexto
```

Dentro del TUI: `/model` (modelo, thinking, effort), `/plan`, `/resume`, `/fork`, `/mcp`, `/raw`,
`/init` (AGENTS.md), `ctrl+v` pega imagen del portapapeles, `esc` interrumpe el turno.

---

## 13. Catálogo de comandos custom de fibonacci

> **Índice canónico.** Todo comando custom de esta máquina vive aquí: funciones y alias de
> `~/.zshrc`, scripts de `~/.local/bin/`, y cómo se invocan. `~/.local/bin` está en `$PATH`
> (`~/.zshrc:147`). El detalle de implementación vive en el apartado del hallazgo; aquí, el
> inventario. Comando nuevo ⇒ fila nueva aquí.

### 13.1 Funciones y alias de shell (`~/.zshrc`)

| Comando | Tipo | Qué hace | Detalle |
|---|---|---|---|
| `refresh [--hard]` | función | Mantenimiento no destructivo + recarga de shell | §9.4 |
| `update` | alias | `sudo pacman -Syu && yay -Syu` | — |
| `cleanup` | función | Borra huérfanos + caché de pacman (pide confirmación) | — |
| `mount-backup` | alias | Monta `backup_critico.vc` (VeraCrypt) en `/mnt/backup` | — |
| `firefox-compat` | alias | Firefox perfil `compatibility` (sin resistFingerprinting) | §11.2 |
| `firefox-private` | alias | Firefox perfil `default` (privacidad máxima) | §11.2 |
| `claude-mem` | alias | Worker de claude-mem (bun) | — |
| `_ollama_switch_model` | widget ZLE (Alt+P) | Cambia `OLLAMA_MODEL` de la sesión (fzf) | — |
| `chpwd` | hook | Precarga `id_github_fibonacci` al entrar a `~/Codes/` | — |

### 13.2 Scripts en `~/.local/bin/`

| Comando | Qué hace | Detalle |
|---|---|---|
| `refresh-system` | Refresh usuario (invocado por `refresh`) | §9.4 |
| `refresh-system-key` | Lanzador de `refresh-system` en cosmic-term visible | §9.4 |
| `secaudit` | Auditoría local de seguridad/integridad, sin root (`--full` añade los lentos) | §13.4 |
| `respaldar-fibonacci` | Respaldo cifrado + verificación de hashes (`--ejecutar`, `--verificar`) | — |
| `safe-eject` | Desmonta USB / VeraCrypt antes de power-off (picker fuzzel) | §2 |
| `safe-mount` | Monta USB (etiqueta/dispositivo/subcadena; picker si TTY; notifica al montar); atajo `mount` + Tab | §2 |
| `screenshot-clip` | Captura región → portapapeles | §9.5 |
| `portal-save-file` | Diálogo `SaveFile` vía D-Bus (usado por `screenshot-clip`) | §9.5 |
| `clip-history` / `clip-history-del` | Historial de portapapeles (fuzzel sobre `cliphist`) | §6 |
| `theme-toggle` | Dark/light COSMIC + propagación a apps | §8.1 |
| `blue-light-toggle` | Toggle gammastep ⚠️ **roto** (notifica, no cambia pantalla) | §8.3 |
| `battery-warn` | Aviso crítico batería ≤5 % (autostart) | §2 |
| `micled-invert` | Invierte LED `micmute` según mute real | §2 |
| `hwinfo` | Snapshot hardware: RAM/disco/térmico, sin root | §2 |
| `open-finanzas` | Abre la plantilla de finanzas del repo privado (detecta lock) | §2 |
| `open` | Abre archivos/dirs con xdg-open, rutas relativas al cwd (sin args: cwd) | §13.5 |
| `claude-desktop` | Lanza Claude Desktop | — |
| `hermes` / `hermes-agent` / `hermes-acp` | Wrappers de Hermes (venv) | — |

`~/.config/battery-alert.sh` — servicio de usuario `battery-alert.service` (§4), umbrales
20 %/10 % con sonido. Distinto de `battery-warn` (autostart, solo ≤5 %).

### 13.3 Reloj / NTP — resync dentro de `refresh` (2026-09-10)

**Servidor elegido: NTP Pool Project (`pool.ntp.org`)**, con fallback a la zona Arch del mismo
pool. Config en drop-in `/etc/systemd/timesyncd.conf.d/10-fibonacci.conf`:

```
[Time]
NTP=pool.ntp.org
FallbackNTP=0.arch.pool.ntp.org 1.arch.pool.ntp.org 2.arch.pool.ntp.org 3.arch.pool.ntp.org
```

**Por qué (los cuatro principios):**

| Principio | Cómo lo cumple | Descartados |
|---|---|---|
| Privacidad | Sin cuentas ni tracking; tu IP solo la ve el servidor NTP (inherente al protocolo) | Cloudflare/Google: centralizan todas las consultas |
| Soberanía / descentralización | Pool comunitario, sin ánimo de lucro, operadores independientes | `time.cloudflare.com`, `time.google.com`: proveedor único |
| Estabilidad | Servidores geocercanos (MX) y stratum bajo; ya era el default compilado de Arch | Servidor de un solo operador |
| Minimalismo | Cero software extra: `systemd-timesyncd` ya viene en Arch | chrony/openntpd: daemon y paquete adicionales |

⚠️ **Caveat de seguridad:** `systemd-timesyncd` **no implementa NTS** (RFC 8915), así que la
hora no va autenticada criptográficamente (posible MITM que desplace el reloj). Impacto real en
una laptop personal: bajo (peor caso, certificados TLS fallan → DoS, no compromiso). Si algún
día prima la seguridad sobre el minimalismo, la ruta es **chrony + NTS** (`nts.netnod.se`,
`ptbtime*.ptb.de`); chrony **reemplaza** a timesyncd, no convive con él.

**Cómo funciona el resync.** `systemd-timesyncd` no tiene verbo "sincronizar ahora"; el
disparador es reiniciar la unidad. Lo hace el helper root
`/usr/local/bin/refresh-system-privileged` (tier normal, §9.4). Antes de reiniciar, el helper
captura el `Offset` que timesyncd midió en su último sondeo (`timedatectl timesync-status`) y lo
emite como `##DELTA time_offset=...` (ej. `-22.193ms`); después emite `##DELTA time_synced=1`.
`refresh-system` cosecha ambos y la notificación muestra
`hora sincronizada (desfase -22.193ms)`. Solo corre si la unidad está habilitada: una máquina
que optó por no usar NTP no se re-activa sola. Snippet añadido como sección 4 del helper, tras
el `fstrim`:

```bash
if systemctl is-enabled --quiet systemd-timesyncd 2>/dev/null; then
    time_offset=$(timedatectl timesync-status 2>/dev/null \
        | awk -F': ' '/^[[:space:]]*Offset:/ {print $2}')
    [ -n "$time_offset" ] && delta time_offset "$time_offset"
    if systemctl restart systemd-timesyncd 2>/dev/null; then
        delta time_synced 1
        log "time: systemd-timesyncd restarted (NTP resync, offset ${time_offset:-?})"
    fi
fi
```

> **Alcance del `desfase`:** es el *residual* que timesyncd ya había medido en su último sondeo
> (hace ≤2 min), no una medición nueva en el instante del `refresh`. Si acaba de sincronizar,
> sale ~0. systemd no documenta la dirección del signo, así que se muestra tal cual lo reporta.

Habilitación persistente (una sola vez):
```bash
sudo systemctl enable --now systemd-timesyncd
timedatectl set-ntp true
timedatectl set-timezone America/Mexico_City   # Guadalajara = America/Mexico_City (no hay zona propia)
```

Verificación:
```bash
timedatectl                                     # synchronized: yes · NTP service: active
timedatectl show-timesync --property=ServerName --property=ServerAddress
sudo /usr/local/bin/refresh-system-privileged   # debe emitir ##DELTA time_offset=... y time_synced=1
```

---

### 13.4 `secaudit` — auditoría local sin root (2026-09-13)

El alias 4-en-1 de `~/.zshrc` se convirtió en script canónico `~/.local/bin/secaudit` (0755).
Sin dependencias, sin red, sin root; se niega a correr como root. Dos tiers: `secaudit` rápido
(~6 s: AUR, IOCs Atomic Arch, payload por hash, persistencia, preload, listeners, procesos) y
`secaudit --full` (~26 s: `pacman -Qk`, SUID/SGID, grep exhaustivo). Exit `0/1/2/3`, log en
`~/.local/state/secaudit.log`, `notify-send` solo con hallazgos. Respaldo en
`~/arch-setup-backup/configs/usr-bin/secaudit`.

> El alias fue **eliminado** de `~/.zshrc` (un alias zsh tapa al binario del `PATH`).

Diseño completo, chequeos, falsos positivos resueltos, síntesis de herramientas evaluadas y
plan de Fase 2 (helper privilegiado + NOPASSWD): **`proyectos/P2/secaudit_auditoria_local.md`**.

---

### 13.5 `open` — apertura de archivos desde terminal (2026-09-27)

Script `~/.local/bin/open` (0755), backend `xdg-open` puro: respeta `~/.config/mimeapps.list`,
así que se comporta igual que el doble clic (texto→codium, markdown→cosmic-edit,
PDF/imágenes→firefox, audio/video→celluloid, directorios→cosmic-files).

| Caso | Comportamiento |
|---|---|
| `open archivo.pdf` | ruta relativa al cwd; `realpath -s` canonicaliza sin resolver symlinks y neutraliza nombres que empiezan con `-` |
| `open a.pdf b.png` | uno o varios; cada archivo independiente, exit 1 si alguno falla |
| `open` sin args | abre el directorio actual en cosmic-files (estilo macOS) |
| archivo inexistente | mensaje a stderr, exit 1, no lanza nada |

Salida: `0` ok · `1` archivo inexistente o fallo de `xdg-open` · `127` sin `xdg-open`.

**Por qué script y no alias:** lección `secaudit` (§13.4) — binario canónico en `~/.local/bin`,
invocable desde cualquier shell y por agentes; `~/.zshrc` no se tocó (cero superficie en el
shell interactivo).

**Caveats:** (1) `xdg-utils` 1.2.1 no reconoce COSMIC en su `detectDE()` (queda vacío →
`DE=generic` → `open_generic`), que resuelve la app con `xdg-mime query filetype` + el `.desktop`
asociado — respeta `mimeapps.list` igual; (2) `xdg-open` 1.2.1 **no soporta `--`** (probado:
"unexpected option" + exit 1); no hace falta, `realpath -s` ya entrega ruta absoluta; (3) si
algún paquete futuro instala `/usr/bin/open`, este script lo tapa por precedencia de
`~/.local/bin` — intencional; (4) no acepta URLs (valida existencia de archivo primero) — para
URLs, `xdg-open` directo.

Respaldo: `~/arch-setup-backup/configs/usr-bin/open`.

**Probado en sesión real 2026-09-27:** `open README.md` → codium (PID con el archivo abierto),
exit 0; `open` sin args → cosmic-files en el cwd; archivo inexistente → stderr + exit 1. La
primera versión usaba `xdg-open --` y fallaba; corregido tras la prueba (stderr de `xdg-open`
ya no se silencia, para diagnóstico).

---

**Regla de mantenimiento:** cualquier hallazgo nuevo sobre config COSMIC (atajo, script, panel,
tema, systemd unit, térmica, energía) se agrega aquí — no crear archivos nuevos para esto.
