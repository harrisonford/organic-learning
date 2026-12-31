#!/bin/bash
# Freeze our own unit while the other line computes, and let it go on afterwards. Usage: yield.sh UNIT
# The other line measures inside its own worker unit, so look at the CPU that unit uses: over half a core is a simulation.
OTHER=organic-astra-research-worker.service
used() { local n; n=$(systemctl --user show -p CPUUsageNSec --value "$OTHER" 2>/dev/null); [[ $n =~ ^[0-9]+$ ]] && echo $((n / 1000000)) || echo 0; }
sleep 3
last=$(used); quiet=0
while systemctl --user is-active -q "$1"; do
    sleep 2
    now=$(used); busy=$((now - last > 1000)); last=$now
    state=$(systemctl --user show -p FreezerState --value "$1")
    if [ $busy = 1 ]; then
        quiet=0
        [ "$state" = running ] && systemctl --user freeze "$1" && echo "$(date +%T) frozen"
    else
        quiet=$((quiet + 1))
        [ $quiet -ge 15 ] && [ "$state" = frozen ] && systemctl --user thaw "$1" && echo "$(date +%T) thawed"
    fi
done
