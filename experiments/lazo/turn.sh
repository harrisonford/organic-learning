#!/bin/bash
# Take turns on the shared machine. The other line only starts, and only measures, when no unit of ours is alive.
# While it waits or works we launch nothing. When it is done, one job of ours goes in, of 25 minutes at most.
# Usage: turn.sh NAME python-module args...       run it outside any organic-plasticidad unit: waiting there would block them
OTHER=organic-astra-research.service
name=organic-plasticidad-$1; shift
exec 9> "${XDG_RUNTIME_DIR:-/tmp}/organic-plasticidad.turn"; flock 9            # one job of ours at a time
free=0; cap=${CAP:-3}                       # CAP: GB this job may use; 2 GB more must be free before it starts
while [ $free -lt 3 ]; do
    state=$(systemctl --user show -p ActiveState --value $OTHER)
    ours=$(systemctl --user list-units --no-legend --state=active 'organic-plasticidad-*.service' | wc -l)
    mem=$(awk '/MemAvailable/ {print int($2 / 1024)}' /proc/meminfo)
    if [ "$state" = inactive ] || [ "$state" = failed ]; then idle=1; else idle=0; fi
    if [ $idle = 1 ] && [ "$ours" = 0 ] && [ "$mem" -ge $((cap * 1024 + 2048)) ]; then free=$((free + 1)); else free=0; fi
    [ $free -lt 3 ] && sleep 4
done
echo "$(date +%T) our turn: $name"
systemd-run --user --wait --pipe --collect --quiet --unit="$name" -p WorkingDirectory="$PWD" -p MemoryMax=${cap}G -p RuntimeMaxSec=1500 \
    -p OOMScoreAdjust=900 -p Nice=15 --setenv=OPENBLAS_NUM_THREADS=1 --setenv=MUJOCO_GL=egl "${PYTHON:-.venv/bin/python}" -B -m "$@" 9>&-
code=$?; echo "$(date +%T) done, exit $code"; exit $code
