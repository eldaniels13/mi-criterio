#!/bin/bash
# bat-log.sh - logger de consumo + guardia de batería de fibonacci.
# Destino: /usr/lib/systemd/system-sleep/bat-log.sh (root, 0755).
#
# Dos responsabilidades independientes, en este orden:
#   1. Logger: una línea CSV por fase. Es la fuente de bat_analyze.py.
#   2. Guardia "correa corta": si la tapa se cierra por debajo de GUARD_PCT y
#      sin cargador, se arma un despertar RTC a LEASH_S. Al volver con la tapa
#      cerrada, se apaga limpio; si abriste la tapa antes, no se apaga nada.
#
# Por qué RTC y no BAT0/alarm: probado el 29-11, la alarma ACPI de batería
# cruzó su umbral dormida sin despertar el equipo (el atributo no se limpió).
# El RTC del chipset sí despierta y es el único actuador real en S3.
#
# Invariantes: el hook nunca debe romper ni retrasar el suspend. Todo fallo se
# ignora (systemd espera al hook antes de suspender) y se reporta al journal.

GUARD_PCT=20    # piso: por debajo, no se duerme sin correa
LEASH_S=3600    # correa: despertar a la hora
LOG=/var/log/bat-sleep.csv
RTC=/sys/class/rtc/rtc0/wakealarm
LID=/proc/acpi/button/lid/LID0/state
STATE=/run/bat-guard.rtc

# Auto-descubre la batería en vez de asumir BAT0 (otro hardware, otra ruta).
BAT=""
for ps in /sys/class/power_supply/*; do
    if [ "$(cat "$ps/type" 2>/dev/null)" = "Battery" ]; then
        BAT=$ps
        break
    fi
done
[ -n "$BAT" ] || exit 0

case "$1" in
    pre|post) ;;
    *) exit 0 ;;
esac

# ---- 1. logger ------------------------------------------------------------
if [ ! -s "$LOG" ]; then
    echo "epoch,iso,phase,action,mem_sleep,energy_uwh,capacity,bat_status,ac" > "$LOG" 2>/dev/null || exit 0
fi

energy=""
if [ -r "$BAT/energy_now" ]; then
    energy=$(cat "$BAT/energy_now" 2>/dev/null)
elif [ -r "$BAT/charge_now" ] && [ -r "$BAT/voltage_now" ]; then
    charge=$(cat "$BAT/charge_now" 2>/dev/null)
    volt=$(cat "$BAT/voltage_now" 2>/dev/null)
    if [ -n "$charge" ] && [ -n "$volt" ]; then
        energy=$(( charge * volt / 1000000 ))
    fi
fi

capacity=$(cat "$BAT/capacity" 2>/dev/null)
status=$(cat "$BAT/status" 2>/dev/null)
mode=$(sed -n 's/.*\[\(.*\)\].*/\1/p' /sys/power/mem_sleep 2>/dev/null)

# AC se lee del suministro Mains (online=1), no del status de la batería:
# `status` miente en ambos sentidos (Not charging con cargador puesto por el
# umbral 50/80, y Charging con un cargador débil de consumo neto negativo).
ac=0
for ps in /sys/class/power_supply/*; do
    [ "$(cat "$ps/type" 2>/dev/null)" = "Mains" ] || continue
    [ "$(cat "$ps/online" 2>/dev/null)" = "1" ] && ac=1
done

echo "$(date +%s),$(date -Is),$1,$2,$mode,$energy,$capacity,$status,$ac" >> "$LOG" 2>/dev/null || exit 0

# ---- 2. guardia (correa RTC) ---------------------------------------------
rtc_clear() {
    printf '0\n' > "$RTC" 2>/dev/null || true
    rm -f "$STATE"
}

# Con AC no se arma: la batería no baja sola. Fuera del piso tampoco: hay
# margen de sobra para el sueño más largo registrado (7.7 h).
rtc_arm() {
    [ "$ac" = 0 ] || { rtc_clear; return 0; }
    docked && { rtc_clear; return 0; }
    [ -n "$capacity" ] && [ "$capacity" -le "$GUARD_PCT" ] || { rtc_clear; return 0; }
    local when
    when=$(( $(date +%s) + LEASH_S ))
    printf '0\n' > "$RTC" 2>/dev/null || true
    if printf '%s\n' "$when" > "$RTC" 2>/dev/null; then
        printf '%s\n' "$when" > "$STATE" 2>/dev/null || true
    else
        echo "bat-log: wakealarm rechazado, correa sin efecto" >&2
    fi
}

# logind es la fuente que decide el suspend por tapa; /proc/acpi puede ir un
# paso atrás justo al reanudar (por eso la máquina se re-suspendía sola y el
# apagado no se ejecutaba).
lid_closed() {
    local v
    v=$(busctl get-property org.freedesktop.login1 /org/freedesktop/login1 \
        org.freedesktop.login1.Manager LidClosed 2>/dev/null | awk '{print $2}')
    case "$v" in
        true) return 0 ;;
        false) return 1 ;;
    esac
    grep -q closed "$LID" 2>/dev/null
}

# Monitor externo conectado = escritorio atendido. Ahí el gauge no es confiable
# (29-11: 42→7 % en 90 s al conectar el dock a 39 W) y no se apaga solo.
docked() {
    local c
    for c in /sys/class/drm/card*-*/status; do
        case "$c" in *eDP*) continue ;; esac
        [ "$(cat "$c" 2>/dev/null)" = "connected" ] && return 0
    done
    return 1
}

# Ventana amplia: si el archivo quedó viejo (crash, reboot no limpio), no se
# apaga por un vencimiento obsoleto.
leash_expired() {
    local armed now
    [ -r "$STATE" ] || return 1
    armed=$(cat "$STATE" 2>/dev/null) || return 1
    [ -n "$armed" ] || return 1
    now=$(date +%s)
    [ "$now" -ge $(( armed - 60 )) ] || return 1
    [ "$now" -le $(( armed + 7200 )) ] || return 1
}

# `systemctl suspend` desde el hook no funciona: systemd-suspend sigue activo
# y el job se ignora. Una unidad transitoria lo corre 2 s después, cuando la
# unidad actual ya terminó.
resleep() {
    systemd-run --on-active=2 --collect /usr/bin/systemctl suspend >/dev/null 2>&1 || true
}

case "$1/$2" in
    pre/suspend)
        rtc_arm
        ;;
    post/suspend)
        if lid_closed; then
            if leash_expired && [ "$ac" = 0 ]; then
                # Igual que resleep: llamar a systemctl desde el hook compite
                # con la transacción de resume. Una unidad transitoria lo hace
                # 2 s después, ya fuera de systemd-suspend.service.
                systemd-run --on-active=2 --collect /usr/bin/systemctl poweroff >/dev/null 2>&1 || true
            else
                # Enchufada mientras dormía, o despertar espurio con la tapa
                # cerrada: no hay que dejarla despierta, se vuelve a dormir.
                resleep
            fi
        fi
        rtc_clear
        ;;
esac

exit 0
