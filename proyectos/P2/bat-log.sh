#!/bin/bash
# bat-log.sh - logger de consumo + guardia de batería de fibonacci.
# Destino: /usr/lib/systemd/system-sleep/bat-log.sh (root, 0755).
#
# Dos responsabilidades independientes, en este orden:
#   1. Logger: una línea CSV por fase. Es la fuente de bat_analyze.py.
#   2. Guardia: en S3 no corre userspace, así que el único actuador posible
#      dormida es el despertador del EC (BAT0/alarm). Se arma en `pre`.
#
# Por qué se re-arma en CADA suspensión: `alarm` es one-shot; el kernel la
# limpia al disparar. Armarla una sola vez deja las noches siguientes sin red.
#
# Invariantes: solo lee sysfs y escribe la alarma; nunca bloquea ni retrasa el
# sleep. Cualquier fallo se ignora (systemd espera al hook antes de suspender).

GUARD_PCT=10
LOG=/var/log/bat-sleep.csv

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

ac=0
for ps in /sys/class/power_supply/*; do
    [ "$(cat "$ps/type" 2>/dev/null)" = "Mains" ] || continue
    [ "$(cat "$ps/online" 2>/dev/null)" = "1" ] && ac=1
done

echo "$(date +%s),$(date -Is),$1,$2,$mode,$energy,$capacity,$status,$ac" >> "$LOG" 2>/dev/null || exit 0

# ---- 2. guardia -----------------------------------------------------------
# La alarma se escribe en la MISMA unidad que *_full: µAh si la batería
# reporta charge_*, µWh si reporta energy_*. Con la unidad equivocada
# despertaría al instante o nunca.
#
# Con AC conectado no se arma: la batería no baja y el EC no dispararía.
# Una alarma vieja tampoco es peligrosa con AC (solo dispara al bajar de %).
arm_alarm() {
    [ "$ac" = 0 ] || return 0
    [ -n "$capacity" ] && [ "$capacity" -gt "$GUARD_PCT" ] || return 0
    local f
    for f in charge_full energy_full; do
        [ -r "$BAT/$f" ] || continue
        echo $(( $(cat "$BAT/$f") * GUARD_PCT / 100 )) > "$BAT/alarm" 2>/dev/null
        return 0
    done
}

case "$1" in
    pre) arm_alarm ;;
esac

exit 0
