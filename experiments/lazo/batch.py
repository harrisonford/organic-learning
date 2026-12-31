"""Several jobs side by side in one turn on the shared machine: python -m experiments.lazo.batch "l11 21,22 41" "hold out/lazo/l06 ..." """
import os
import shlex
import subprocess
import sys
import time

if __name__ == "__main__":
    t, env = time.time(), os.environ | {"WORKERS": os.environ.get("WORKERS", "7")}
    jobs = [(a, subprocess.Popen([sys.executable, "-B", "-m", f"experiments.lazo.{shlex.split(a)[0]}", *shlex.split(a)[1:]], env=env,
                                 stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)) for a in sys.argv[1:]]
    bad = 0
    for a, p in jobs:                                           # each job's output whole, in the order asked
        out = p.communicate()[0]
        bad |= p.returncode != 0
        print(f"=== {a}\n{out}=== exit {p.returncode}, {time.time() - t:.0f} s\n", flush=True)
    sys.exit(bad)
