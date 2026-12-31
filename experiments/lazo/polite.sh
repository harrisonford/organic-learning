#!/bin/bash
# Freeze our own unit while the other line is measuring, and let it go on afterwards. Usage: polite.sh UNIT
sleep 5
while systemctl --user is-active -q "$1"; do
    busy=$(systemctl --user list-units --no-legend --state=active 'organic-astra-r[0-9]*.service' | grep -c running)
    state=$(systemctl --user show -p FreezerState --value "$1")
    if [ "$busy" -gt 0 ] && [ "$state" = running ]; then systemctl --user freeze "$1" && echo "$(date +%T) frozen"; fi
    if [ "$busy" -eq 0 ] && [ "$state" = frozen ]; then systemctl --user thaw "$1" && echo "$(date +%T) thawed"; fi
    sleep 3
done
