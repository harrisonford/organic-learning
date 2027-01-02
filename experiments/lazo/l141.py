"""L141: the other half of the fly's rule, written again (centre.py, order="primed": dopamine strengthens only the synapses of Kenyon cells that were silent when it came), on the bench of L139 and in the life of L140.
The first form (order=True) strengthened a cell while it fired with dopamine whenever it fired below 100 Hz, against the paper; in the life of L140, where a thing in front fires its cells at about half that,
it undid half of every prize. Nothing else changes: the same robot, things, prize, trials and episodes; the arms keep their names.
bench   prize, both, apart, relief of L139
life    hungry, fed of L140
python -m experiments.lazo.l141 FOLDER_OF_F03_LIVES [bench,life] [cords]; python -m experiments.lazo.l141 table"""
import multiprocessing as mp
import os
import sys
import time
from pathlib import Path

from . import l02, l68, l98, l129, l139, l140
from .l136 import OUTS, SHARE, TRIALS

G, OUT = l02.G, Path("out/lazo/l141")
BENCH = dict(prize=("PAM01", "primed", 1., 1), both=("PAM01", "primed", 1., 2), apart=("PAM01", "primed", 5., 2), relief=("PPL103", "primed", 1., 1))
LIFE = dict(hungry=(True, "primed"), fed=(False, "primed"))


def run(job):
    return job[0], getattr(l139 if job[0] == "bench" else l140, "life")(job[1])


if __name__ == "__main__":
    os.environ.setdefault("MUJOCO_GL", "egl")
    t0 = time.time()
    l139.ARMS, l140.ARMS, l139.OUT, l140.OUT = BENCH, LIFE, OUT, OUT
    if sys.argv[1] == "table":
        l139.table(BENCH, (21, 22, 23))
        sys.exit(l140.table(LIFE, (21, 22, 23)))
    G["folder"] = sys.argv[1]
    parts, seeds = (sys.argv[2] if len(sys.argv) > 2 else "bench,life").split(","), [int(x) for x in (sys.argv[3] if len(sys.argv) > 3 else "21,22,23").split(",")]
    l68.ready()
    l98.setup("steady")
    G["map"] = {s: [(ix, 1)] for s, ix in l129.steers().items()}
    jobs = [("bench", (a, s, SHARE, TRIALS)) for s in seeds for a in BENCH if "bench" in parts] + [("life", (a, s, l140.EPISODES)) for s in seeds for a in LIFE if "life" in parts]
    with mp.get_context("fork").Pool(int(os.environ.get("WORKERS", 3)), maxtasksperchild=1) as pool:
        for part, got in pool.imap_unordered(run, jobs, chunksize=1):
            if part == "bench":
                arm, seed, T, K = got
                i = OUTS.index("MBON32" if arm == "relief" else "MBON27")
                print(f"{arm:<7} cord {seed} | toward A {' > '.join(f'{x:+.0f}' for x in T[:, 0])} deg, toward B {' > '.join(f'{x:+.0f}' for x in T[:, 1])} | {OUTS[i]}: A says x{' x'.join(f'{k[0][i]:.2f}' for k in K)}, B says x{' x'.join(f'{k[1][i]:.2f}' for k in K)} | {round(time.time() - t0)} s", flush=True)
            else:
                arm, seed, r, log, kept = got
                a = l140.arrivals(log)
                print(f"{arm:<7} cord {seed} | in front, dot/A/B: fed {r[0].round(2)} hungry {r[1].round(2)} > fed {r[2].round(2)} hungry {r[3].round(2)} | arrived at A {a[0][2]}+{a[0][3]} of {a[0][0]}, at B {a[1][2]}+{a[1][3]} of {a[1][0]} | left on MBON27 of A {kept[0]:.2f}, of B {kept[1]:.2f} | {round(time.time() - t0)} s", flush=True)
    if "bench" in parts:
        l139.table(BENCH, seeds)
    if "life" in parts:
        l140.table(LIFE, seeds)
    print(round(time.time() - t0), "s")
