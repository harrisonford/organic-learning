"""What quiets each need, learned and not given. Arithmetic, no fly.

A robot that already knows how to face a thing and to advance (that is H2's cord; here it is given). In the room, 12 kinds of thing. 3 needs, each relieved by
touching ONE kind; nobody says which. Each need grows from 0 to 1 in 3 minutes, and the loudest one speaks. At minute 30 every need starts asking for another kind.
Arms "gate...": one gate of the eye is open at a time and it twitches. A need keeps the gate that was open when it went quiet: contact += minus the change of the
complaint x the gates lately open, zero sum over gates. It is H1's rule. In "gatehush" the complaint also quiets on sight, and comes back if nothing was relieved.
Arms "learned", "late.", "slow.": another rule, for comparison. At a touch, a contact grows by what the relief exceeded what the contact promised (Rescorla and Wagner).

  python -I experiments/ideas/enchufe.py SEED [ARM ...]      64 lives at once, about 30 s an arm
Prints meals per minute of each need (median life) and of its worst fed need, in minutes 20-30, 30-40 and 50-60."""
import sys

import numpy as np

LIVES, NEEDS, THINGS, DT, ROOM, NEAR = 64, 3, 12, .05, 4., .25
relu = lambda a: np.maximum(0, a)
ARMS = {"given": "contacts put by hand, and put again after the change", "learned": "contacts learned", "never": "no contacts: it wanders",
        "other": "learned from the relief of another life", "late2": "learned, relief comes 2 s after the touch", "late5": "relief 5 s after", "late20": "relief 20 s after",
        "slow5": "relief 5 s after, and the trace lasts 10 s", "slow20": "relief 20 s after, and the trace lasts 10 s",
        "gate": "the rule of H1: a need keeps the gate that quiets it", "gateopen": "the rule of H1, and the complaint has no ceiling", "gatehush": "the rule of H1, and the complaint quiets on sight and comes back if nothing was relieved",
        "gatehushopen": "the rule of H1, quiets on sight, no ceiling", "gatehushother": "the same, with the complaint of another life", "gatehush2": "the same, relief felt 2 s after the touch", "gatehush5": "the same, relief felt 5 s after",
        "gateother": "the rule of H1 with the relief of another life", "gatechance": "gates open by chance",
        "gate5": "the rule of H1, relief 5 s after", "gategiven": "gates put by hand, and put again after the change"}


def live(arm, seed, minutes=60, change=30):
    rng, n = np.random.default_rng(seed), np.arange(LIVES)
    cure = np.argsort(rng.random((LIVES, THINGS)), 1)[:, :NEEDS]                                  # which thing relieves each need
    gated, hand = arm.startswith("gate"), arm in ("given", "gategiven")
    late, tau = int("".join(c for c in arm if c.isdigit()) or 0), 10 if arm.startswith("slow") else 2
    gate, held, past = rng.integers(0, THINGS, LIVES), np.zeros(LIVES), []
    table = lambda: np.eye(THINGS)[cure]
    v = table() if hand else np.zeros((LIVES, NEEDS, THINGS))
    at, head, thing = rng.uniform(0, ROOM, (LIVES, 2)), rng.uniform(-np.pi, np.pi, LIVES), rng.uniform(0, ROOM, (LIVES, THINGS, 2))
    said = None
    need, on, trace, drift = rng.uniform(0, 1, (LIVES, NEEDS)), np.zeros(LIVES, int), np.zeros((LIVES, THINGS)), np.zeros(LIVES)
    cry = need
    wait, meals, right = [], np.zeros((3, LIVES, NEEDS)), []
    for s in range(round(minutes * 60 / DT)):
        m = s * DT / 60
        if s == round(change * 60 / DT):
            right.append(v[n[:, None], np.arange(NEEDS), cure].mean())
            cure = (cure + 1 + rng.integers(0, THINGS - 1, (LIVES, 1))) % THINGS                  # every need now asks for another thing
            v = table() if hand else v
        to = thing - at[:, None]
        far = np.linalg.norm(to, axis=2)
        side = (np.arctan2(to[..., 1], to[..., 0]) - head[:, None] + np.pi) % (2 * np.pi) - np.pi
        seen = np.exp(-far / 1.5) * relu(np.cos(side))
        if gated:                                                                                 # one gate open at a time; it twitches: every 4 s, or at a touch, the loudest need opens one
            new = held <= 0
            gate = np.where(new, np.argmax(v[n, on] + rng.normal(0, .25, (LIVES, THINGS)), 1), gate)
            held = np.where(new, 4, held - DT)
        open_ = np.eye(THINGS)[gate] if gated else 1.
        trace += ((open_ * (far < 9) if gated else seen) - trace) * DT / tau
        on = np.argmax(need + .15 * (np.arange(NEEDS) == on[:, None]), 1)
        mine = v[n, on] * open_
        want = need[n, on] * relu(1 - 1.5 * (mine * seen).sum(1))
        drift += -drift * DT / 1. + rng.normal(0, 1.5, LIVES) * np.sqrt(DT)
        pull = ((open_ if gated else mine) * np.sin(side) * (np.abs(side) < 2.4)).sum(1) * need[n, on]
        head = head + DT * (3 * pull + drift)
        at = np.clip(at + DT * (.1 + .5 * want)[:, None] * np.stack([np.cos(head), np.sin(head)], 1), 0, ROOM)
        touch = far < NEAR
        hit = touch[n[:, None], cure] & (need > .2)
        need = np.where(hit, 0, np.minimum(1, need + DT / 60 / NEEDS))
        if gated and arm not in ("gatechance", "gategiven"):                                      # the whole rule: minus the change of the need, times the gates that were open; zero sum over gates
            past.append(hit)
            felt = past.pop(0) if len(past) > late / DT else np.zeros_like(hit)                   # the relief as the need feels it, late or not
            cry = np.where(felt, 0, np.minimum(np.inf if "open" in arm else 1, cry + DT / 60 / NEEDS))
            say = cry * (relu(1 - 1.5 * (v * (open_ * seen)[:, None]).sum(2)) if "hush" in arm else 1)
            fall = 0 * say if said is None else said - say
            said = say
            v = v + .5 * (np.roll(fall, 1, 0) if "other" in arm else fall)[..., None] * (trace - trace.mean(1, keepdims=True))[:, None]
            v = np.clip(v, 0, 1)
        if touch.any():
            k = 0 if 20 <= m < change else 1 if change <= m < change + 10 else 2 if m >= minutes - 10 else None
            if k is not None:
                meals[k] += hit / 10
            wait.append((s + round(late / DT), touch.any(1), hit))
            held = np.where(touch.any(1), 0, held)
            thing = np.where(touch[..., None], rng.uniform(0, ROOM, thing.shape), thing)
        while wait and wait[0][0] <= s:
            _, who, fell = wait.pop(0)
            if gated or arm in ("given", "never"):
                continue
            if arm == "other":
                fell = fell[rng.permutation(LIVES)]
            cue = trace / np.maximum(1e-9, trace.max(1, keepdims=True))
            ready = (need > .2) | fell                                                            # a need that is asleep learns nothing
            miss = fell - (v @ cue[..., None])[..., 0]
            v = np.clip(v + .3 * (miss * ready * who[:, None])[..., None] * cue[:, None] ** 2, 0, 1)
    right.append(v[n[:, None], np.arange(NEEDS), cure].mean())
    return meals, right, v


if __name__ == "__main__":
    seed = int(sys.argv[1])
    for arm in sys.argv[2:] or ARMS:
        meals, right, v = live(arm, seed)
        print(f"{seed} | {ARMS[arm]} | " + " | ".join(f"{np.median(k.mean(1)):.2f} {np.median(k.min(1)):.2f}" for k in meals) + " | contact on the right thing " + " ".join(f"{r:.2f}" for r in right) + f", on each wrong one {(v.sum() / v[..., 0].size - right[-1]) / (THINGS - 1):.2f}", flush=True)
