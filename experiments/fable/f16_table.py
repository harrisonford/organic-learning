"""F16: what its predictions ask for, read from the lives in out/fable/f11/NAME and the benches kept in out/fable/sentidos.
python -m experiments.fable.f16_table f16                    the touch through AN_LAL_1 (F16, F16b)
python -m experiments.fable.f16_table f16c AN_multi_63       the touch through another line: its answer is read from suben.npz"""
import json
import sys
from pathlib import Path

import numpy as np

FLEES = ("LPLC2", "LC6", "LC16", "LC15", "LC22", "LC12", "LC4", "LPLC1")
YES, NO = ("LC16", "LC22", "LC6"), ("LPLC2", "LC4", "LC25")
ALL = ("LC16", "LC22", "LC6", "LC15", "LC11", "LC12", "LC10d", "LC10a", "LC21", "LC17", "LPLC1", "LC9", "LC4", "LPLC2", "LC25")


def rank(x):
    return np.argsort(np.argsort(x)).astype(float)


if __name__ == "__main__":
    lives = [json.loads(p.read_text()) for p in Path("out/fable/f11", sys.argv[1]).glob("*.json")]
    kind = lambda j: "no brain, touch" if not j["brain"] else ("touch" if j.get("touch") else "no touch")
    arm = lambda j: kind(j) if j["body"] == "libre" else f"{j['body']}, {kind(j)}"
    by = {(arm(j), j["seed"]): j for j in lives}
    for a in sorted({x for (x, s) in by}, key=lambda x: (x.split(",")[0] if "," in x and not x.startswith("no brain") else "", x)):
        for seed in sorted(s for (x, s) in by if x == a):
            j = by[a, seed]
            e, lt, ft = j.get("exam"), j.get("light", {}), j.get("felt", {})
            print(f"{a:22s} seed {seed} | wired {j['wired']} | front at the wall {ft.get('share')} of the nest, begins {ft.get('begins')} times, turned {ft.get('turned')} deg/s"
                  + "".join(f" | {k}: contact {j[k]['contact']}, on the units that pull back {j[k]['back']}" for k in ("mdn", "feel") if k in j))
            if "wall" in j:
                print("    pushed to the wall, left 3 s: " + "; ".join(f"back {r['back'] * 100:+.1f} cm, touching at the end {r['touching']:.1f}" if r["reached"] else "never reached" for r in j["wall"]))
            if e:
                print(f"    exam: front {e['front']:.2f}, error {e['err']:.0f} deg")
            if lt:
                print("    both sides lit 1 s, cm forward: " + ", ".join(f"{t} {lt[t + ' both']['forward'] * 100:+.1f}" for t in ALL if t + " both" in lt))
                turn = {t: (lt[t + " left"]["turn"] - lt[t + " right"]["turn"]) / 2 for t in FLEES + ("LC10a", "LC10d")}
                print(f"    one side lit: of the 8 that flee, away (under -2 deg) {sum(turn[t] < -2 for t in FLEES)} | LC10a {turn['LC10a']:+.0f}, LC10d {turn['LC10d']:+.0f} deg")
    for yes in sorted(x for x in {x for (x, s) in by} if x.endswith("touch") and not x.endswith("no touch") and "no brain" not in x):
        no = yes[:-5] + "no touch"
        seeds = sorted(s for (x, s) in by if x == yes and (no, s) in by and "light" in by[x, s] and "light" in by[no, s])
        if not seeds:
            continue
        z = np.load("out/fable/sentidos/tacto.npz")
        t = z["touch"]
        if len(sys.argv) > 2:
            u = np.load("out/fable/sentidos/suben.npz")
            t = u["rate"][[str(x) for x in u["names"]].index(sys.argv[2])]
        from experiments.lazo.brain import Fly
        mdn = Fly().type[z["dn"]] == "MDN"
        share, only = {}, {}
        for k, r in zip(z["types"], z["rate"]):
            share[str(k)], only[str(k)] = float(t @ r / (t @ t)), float(t[mdn] @ r[mdn] / max(t[mdn] @ t[mdn], 1e-9))
        extra = {k: [(by[yes, s]["light"][k + " both"]["forward"] - by[no, s]["light"][k + " both"]["forward"]) * 100 for s in seeds] for k in ALL}
        print(f"\n{yes}: cm the robot with touch goes back beyond the one without, both sides lit (negative = farther back), seeds {seeds}; and the share of the touch's answer the type fires in the bench")
        for k in ALL:
            print(f"    {k:6s} share {share[k]:.2f}, through the MDN alone {only[k]:.2f} | " + " · ".join(f"{x:+.1f}" for x in extra[k]) + ("   <- predicted to go back" if k in YES else "   <- predicted not to" if k in NO else ""))
        a, b = rank([share[k] for k in ALL]), rank([-np.mean(extra[k]) for k in ALL])
        print(f"rank correlation over the {len(ALL)} types between the bench's share and how much farther back it goes: {np.corrcoef(a, b)[0, 1]:+.2f}"
              f" | with the share through the MDN alone: {np.corrcoef(rank([only[k] for k in ALL]), b)[0, 1]:+.2f}")
