#!/bin/bash
# bat-log.sh - registra energía de batería antes/después de cada sleep.
# Destino: /usr/lib/systemd/system-sleep/bat-log.sh (root, 0755).
# Solo lee sysfs y agrega una línea a un CSV; no toca swap, discos ni firmware.

LOG=/var/log/bat-sleep.csv
BAT=/sys/class/power_supply/BAT0

case "$1" in
    pre|post) ;;
    *) exit 0 ;;
esac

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
exit 0
