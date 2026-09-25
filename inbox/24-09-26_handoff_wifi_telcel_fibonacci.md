# Handoff — WiFi "<SSID>" no conecta en fibonacci

**Fecha:** 2026-09-24
**Máquina:** fibonacci (Dell Latitude, Arch Linux + COSMIC)
**Estado actual:** Sin resolver. Workaround activo: **USB tethering desde Cubot (Type-C a Type-C, "Uso de red compartido por USB")** — la laptop tiene internet vía esa vía, no vía WiFi.

---

## Objetivo

Conectar `wlo1` (WiFi interno de fibonacci) a la red `<SSID>`, un módem 4G Huawei HH41NH (TCL Communication) al que el Cubot KingKong 8 sí conecta sin problema. Panel admin del router en `http://192.168.1.1` (visible en etiqueta física).

## Síntoma

`nmcli`/`nmtui`/COSMIC Network Settings intentan conectar, piden password, aceptan el password (confirmado carácter por carácter contra el QR de "Compartir WiFi" de Android: `<password>`), pero la conexión **nunca completa**. Termina en:

```
Error: Timeout expired (90 seconds)
```
o
```
state change: config → failed (reason 'no-secrets', managed-type: 'full')
```

## Causas descartadas (con evidencia — no reinvestigar)

1. **Password incorrecto.** Verificado carácter por carácter vía QR de Android (Cubot conectado → "Compartir WiFi" → contraseña en texto plano: `<password>`). Coincide con lo tecleado en `nmtui`/`nmcli --ask`.
2. **Keyring/secretos de NetworkManager.** `gnome-keyring-daemon.service` no existe en este sistema (COSMIC usa `org.freedesktop.impl.portal.desktop.cosmic.service`). Se probó `nmcli connection up --ask` pidiendo el password directo en terminal (sin depender de ningún keyring) — igual falla.
3. **MAC address aleatoria (privacidad).** Se forzó `802-11-wireless.cloned-mac-address permanent` en el perfil. Sigue fallando igual.
4. **WPA3/SAE/PMF.** Descartado con evidencia de scan real (`wpa_cli -i wlo1 scan_results`):
   ```
   <BSSID>  2452 MHz  -61  [WPA2-PSK-CCMP+TKIP][WPS][ESS]  <SSID>
   ```
   Es WPA2-PSK puro (CCMP+TKIP mixto), sin SAE. PMF confirmado en `0` (default/disabled) vía `nmcli connection show ... | grep pmf`. Se forzó `802-11-wireless-security.key-mgmt wpa-psk` explícito — sigue fallando.
5. **Banda 5GHz.** Descartado — el intento ocurre en 2452 MHz (canal 9, banda 2.4GHz).
6. **Regulatory domain (`iw reg`).** **Nunca verificado** — el paquete `iw` no estaba instalado y no había internet para instalarlo (paradoja ya resuelta: ver Próximos pasos, ahora hay tethering USB).
7. **AppArmor bloqueando NetworkManager.** Sin evidencia en `journalctl -u apparmor` (grep vacío), pero no se hizo auditoría exhaustiva.

## Hallazgo clave — el log real

El log que importa **no es** `wpa_supplicant@wlo1.service` (esa unidad templated existe pero está `inactive (dead)`). El proceso real es la unidad simple, que sí maneja `wlo1` vía NetworkManager/D-Bus:

```bash
systemctl status wpa_supplicant.service   # activo, PID persistente
```

Log capturado en tiempo real durante un intento de conexión (`journalctl -u wpa_supplicant -f` en paralelo con `nmcli connection up ... --ask`):

```
wlo1: SME: Trying to authenticate with <BSSID> (SSID='<SSID>' freq=2452 MHz)
wlo1: Trying to associate with <BSSID> (SSID='<SSID>' freq=2452 MHz)
wlo1: Added BSSID <BSSID> into ignore list, ignoring for 10 seconds
wlo1: CTRL-EVENT-SSID-TEMP-DISABLED id=0 ssid="<SSID>" auth_failures=2 duration=20 reason=CONN_FAILED
```

**Esto es lo importante:** el fallo ocurre en la fase de **`associate`**, ANTES de cualquier intercambio de 4-way handshake / PSK. Nunca aparece `WRONG_KEY`, nunca se ve intento de handshake. Es un **rechazo de asociación 802.11 a nivel de capa de enlace**, no un problema de credenciales ni de cifrado. Esto descarta definitivamente cualquier teoría de password, keyring, cifrado o PMF — el AP está rechazando la asociación misma.

## Hipótesis vigentes (no confirmadas, orden de probabilidad)

1. **Filtro MAC (whitelist) en el router Huawei HH41NH.** Si el Cubot ya está en una whitelist (por aprobación previa) y la laptop no, cualquier MAC de la laptop —incluso fija— sería rechazada justo en `associate`, que es exactamente el síntoma observado.
2. **Límite de clientes simultáneos** del router (routers 4G Huawei suelen limitar 8-10 dispositivos).
3. **`iw reg` (regulatory domain) mal configurado**, causando rechazo de asociación en ciertos canales/potencias. Nunca descartado por falta de `iw`.

## Próximos pasos (ya hay internet vía USB tethering del Cubot)

```bash
# 1. Instalar iw
sudo pacman -S iw

# 2. Verificar regulatory domain
iw reg get
# Si no dice MX o dice "00" (world/unset):
sudo iw reg set MX
sleep 2
nmcli connection up "<SSID>"

# 3. Ver capacidades reales de wlo1 (restricción de canal/potencia)
iw dev wlo1 info
iw phy | grep -A 20 "Frequencies"
```

Si `iw reg` no resuelve, ir directo a la causa más probable — **revisar el router** desde el navegador del Cubot (ya conectado a esa red):

```
http://192.168.1.1
```

- Login admin (credenciales no capturadas en esta sesión — probar defaults del HH41NH o buscar documentación TCL/Huawei).
- Buscar **"Filtro MAC" / "MAC Filter" / "Control de acceso" / "Access Control"**.
- Si está en modo whitelist: agregar la MAC de `wlo1`:
  ```bash
  ip addr show wlo1 | grep ether
  ```
  (Ojo: hay dos perfiles de conexión distintos creados durante el troubleshooting — uno con `cloned-mac-address permanent` aplicado y otro sin — confirmar cuál MAC exacta quedó activa antes de whitelistear, ver sección siguiente.)
- Si no hay filtro MAC: revisar **límite de dispositivos conectados** en el mismo panel.

## Estado de las conexiones NetworkManager duplicadas

Se crearon **dos perfiles** con el mismo SSID durante el troubleshooting (uno original vía `nmcli`, otro vía `nmtui`, UUIDs distintos). Revisar antes de seguir probando:

```bash
nmcli connection show | grep -i telcel
```

Una vez resuelto el filtro MAC del router, limpiar y dejar un solo perfil:

```bash
nmcli connection delete "<SSID>"   # repetir por cada UUID duplicado
nmcli device wifi connect "<SSID>" password "<password>"
```

## Contexto de la máquina (para no reabrir teorías ya descartadas)

- fibonacci corre COSMIC (Wayland), con endurecimiento de privacidad documentado (MAC randomization por defecto en NetworkManager — ver `topics/system-administration.md` en memoria del proyecto y `COSMIC_setup_custom.md`).
- No hay VPN activa ni interfaces tunnel.
- No hay evidencia de AppArmor bloqueando NetworkManager específicamente (sin auditoría exhaustiva).
- El bug conocido de "sudo rechaza contraseña correcta" (documentado en `COSMIC_setup_custom.md` §9.1, fix `Super+Espacio`) **no aplica aquí** — se confirmó que el problema es rechazo de asociación 802.11, no de tecleo de contraseña.

## Resumen para continuar

El problema **no está en Linux, NetworkManager, wpa_supplicant, password, cifrado, ni MAC randomization** — todo eso fue probado y descartado con evidencia de logs. El punto de falla es el **`associate` con el AP**, lo cual apunta casi con certeza a una **configuración del lado del router** (filtro MAC o límite de clientes). El siguiente paso obligatorio es entrar al panel admin del router (`192.168.1.1`) desde el Cubot y revisar esa configuración — no hay más diagnóstico útil que hacer del lado de la laptop sin antes descartar esto. En paralelo, con internet ya disponible vía tethering, verificar `iw reg` por completitud.
