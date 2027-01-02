"""F34's table: time with the ball ahead, sated and hungry, each cord, with the brain whole and cut.   python -m experiments.fable.f34_tabla"""
import json

from .f19 import OUT

ARMS = (("whole", "f34_entero", 100.), ("no seam", "f34_costura", 100.), ("no seam, hunger 81 Hz", "f34_igual", 81.), ("no neck", "f34_cuello", 100.))
SEEDS = range(91, 98)

if __name__ == "__main__":
    got = {}
    for arm, name, hz in ARMS:
        for p in (OUT / name).glob("*.json"):
            j = json.loads(p.read_text())
            got[arm, j["seed"], j["hz"] > 0] = j["read"]
    got.update({("no seam, hunger 81 Hz", s, False): got["no seam", s, False] for s in SEEDS if ("no seam", s, False) in got})
    for what, key, form in (("ball ahead, share of the time", "ahead", "{:.2f}"), ("turned, deg/s", "turned", "{:.0f}"), ("advanced, m", "forward", "{:+.1f}")):
        print(f"\n{what}: sated -> hungry, cords 91 to 97")
        for arm, _, _ in ARMS:
            row = [(got.get((arm, s, False)), got.get((arm, s, True))) for s in SEEDS]
            print(f"{arm:22s} | " + " · ".join((form.format(a[key]) if a else "  ? ") + " -> " + (form.format(b[key]) if b else "  ? ") for a, b in row))
    print("\nball ahead, hungry minus sated; and sated against the whole brain")
    for arm, _, _ in ARMS:
        d = [got[arm, s, True]["ahead"] - got[arm, s, False]["ahead"] for s in SEEDS if (arm, s, True) in got and (arm, s, False) in got]
        e = [abs(got[arm, s, False]["ahead"] - got["whole", s, False]["ahead"]) for s in SEEDS if (arm, s, False) in got and ("whole", s, False) in got]
        print(f"{arm:22s} | " + " ".join(f"{x:+.2f}" for x in d) + f" | rises 0.3 or more in {sum(x >= .3 for x in d)} of {len(d)}, under 0.15 in {sum(x < .15 for x in d)} | "
              f"sated within 0.1 of the whole brain in {sum(x <= .1 for x in e)} of {len(e)}")
