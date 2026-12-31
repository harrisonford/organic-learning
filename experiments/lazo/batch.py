"""Several jobs in one turn on the shared machine, side by side; "then" starts a new group when the one before is done.
python -m experiments.lazo.batch "l11 21,22 41" "hold out/lazo/l06 ..." then "l12 born all 71" """
import os
import shlex
import subprocess
import sys
import time

if __name__ == "__main__":
    t, env, bad = time.time(), os.environ | {"WORKERS": os.environ.get("WORKERS", "7")}, 0
    groups = [[]]
    for a in sys.argv[1:]:
        groups.append([]) if a == "then" else groups[-1].append(a)
    for group in groups:
        jobs = [(a, subprocess.Popen([sys.executable, "-B", "-m", f"experiments.lazo.{shlex.split(a)[0]}", *shlex.split(a)[1:]], env=env,
                                     stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)) for a in group]
        for a, p in jobs:                                       # each job's output whole, in the order asked
            out = p.communicate()[0]
            bad |= p.returncode != 0
            print(f"=== {a}\n{out}=== exit {p.returncode}, {time.time() - t:.0f} s\n", flush=True)
    sys.exit(bad)
