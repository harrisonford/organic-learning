#!/bin/bash
# The fable line beside the other two, without turns: cores 5-7 of 8 (the plasticity line keeps to 0-4), CAP MB, one job of ours at a time.
# It does not start in the three minutes before :00 and :30, when the Astra line measures free memory for its own research, nor unless
# CAP + 2 GB are free. Usage: experiments/fable/run.sh NAME python-module args...     log in out/fable/log/NAME.txt
name=organic-fable-$1; shift
cap=${CAP:-1400}
mkdir -p out/fable/log
exec 9> "${XDG_RUNTIME_DIR:-/tmp}/organic-fable.turn"
flock 9
while :; do
    m=$((10#$(date +%M) % 30))
    free=$(awk '/MemAvailable/ {print int($2 / 1024)}' /proc/meminfo)
    [ $m -lt 27 ] && [ "$free" -ge $((cap + 2048)) ] && break
    sleep 5
done
echo "$(date +%T) beside the other lines: $name, $free MB free"
systemd-run --user --wait --pipe --collect --quiet --unit="$name" -p WorkingDirectory="$PWD" -p CPUAffinity='5-7 13-15' -p MemoryMax=${cap}M \
    -p RuntimeMaxSec=${MAXSEC:-9000} -p OOMScoreAdjust=900 -p Nice=15 --setenv=OPENBLAS_NUM_THREADS=1 --setenv=OMP_NUM_THREADS=1 --setenv=MUJOCO_GL=egl \
    --setenv=WORKERS=${WORKERS:-3} "${PYTHON:-$HOME/organic-learning/.venv/bin/python}" -B -m "$@" 9>&-
code=$?; echo "$(date +%T) done, exit $code"; exit $code
