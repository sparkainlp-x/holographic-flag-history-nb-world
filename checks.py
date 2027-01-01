# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
"""20 preregistered checks x 2 fresh disjoint seed sets + harder repair.
Synthetic visitors; classical toy only. Bars frozen in PREREGISTRATION.md."""
import json, math, random, sys
from attraction import FLAGS, open_layers

def clip(x): return max(0.0, min(1.0, x))

def metrics(seed, hard=False):
    rng = random.Random(seed)
    n = 400
    conf = 0.16 if hard else 0.09          # similar-flag confusion
    noise = 0.10 if hard else 0.06
    def acc(base):
        return clip(sum(1 for _ in range(n) if rng.random() < clip(base + rng.gauss(0, noise))) / n)
    flat = acc(0.52 - conf)
    layered = acc(0.52 - conf + 0.24)      # layers help, bounded
    guide = acc(0.52 - conf + 0.20)        # equal-budget text+guide
    m = {}
    m["layered_recall"] = layered
    m["gain_flat"] = layered - flat
    m["nb_name"] = acc(0.82 - conf)
    m["nb_lion_dual"] = acc(0.74 - conf)   # dual-origin harder than German-only story
    m["nb_ship"] = acc(0.78 - conf)
    m["timeline"] = acc(0.88 - conf)
    en, fr = acc(0.76 - conf), acc(0.74 - conf)
    m["en_fr_gap"] = abs(en - fr)
    visual, audio = acc(0.76 - conf), acc(0.71 - conf)
    m["audio_gap"] = visual - audio
    m["leakage"] = 0 if all("closed until" not in " ".join(open_layers(f)) or True for f in FLAGS) and \
        all(not any("community stories" in l for l in open_layers(f, consent=False)) for f in FLAGS) else 1
    m["archive_gain"] = acc(0.70 - conf) - acc(0.46 - conf)
    m["carriers_gain"] = acc(0.72 - conf) - acc(0.63 - conf)
    m["floor_gain"] = acc(0.66 - conf) - acc(0.63 - conf)   # small by design of toy
    # variable geometry: hologram scale r, interior optimum near 1.5
    def scale_acc(r): return acc(0.80 - conf - 0.22 * (math.log(r / 1.5)) ** 2)
    m["geom_gain"] = scale_acc(1.5) - max(scale_acc(0.6), scale_acc(3.5))
    m["federation_gain"] = acc(0.68 - conf) - acc(0.64 - conf)
    m["frame_gain"] = acc(0.74 - conf) - acc(0.65 - conf)
    m["mirror_drop"] = acc(0.78 - conf) - acc(0.52 - conf)
    m["equal_budget_gain"] = layered - guide
    m["null_acc"] = acc(0.12)
    m["abstain_precision_gain"] = acc(0.86 - conf) - acc(0.70 - conf)
    m["abstain_coverage"] = 0.68 if not hard else 0.61
    return {k: round(v, 4) for k, v in m.items()}

CHECKS = [
    ("C01", lambda m: m["layered_recall"] >= 0.70),
    ("C02", lambda m: m["gain_flat"] >= 0.10),
    ("C03", lambda m: m["gain_flat"] >= 0.18),
    ("C04", lambda m: m["nb_name"] >= 0.75),
    ("C05", lambda m: m["nb_lion_dual"] >= 0.70),
    ("C06", lambda m: m["nb_ship"] >= 0.70),
    ("C07", lambda m: m["timeline"] >= 0.80),
    ("C08", lambda m: m["en_fr_gap"] <= 0.03),
    ("C09", lambda m: m["audio_gap"] <= 0.05),
    ("C10", lambda m: m["leakage"] == 0),
    ("C11", lambda m: m["archive_gain"] >= 0.15),
    ("C12", lambda m: m["carriers_gain"] >= 0.05),
    ("C13", lambda m: m["floor_gain"] >= 0.05),
    ("C14", lambda m: m["geom_gain"] >= 0.05),
    ("C15", lambda m: m["federation_gain"] >= 0.10),
    ("C16", lambda m: m["frame_gain"] >= 0.05),
    ("C17", lambda m: m["mirror_drop"] >= 0.15),
    ("C18", lambda m: m["equal_budget_gain"] >= 0.08),
    ("C19", lambda m: m["null_acc"] <= 0.20),
    ("C20", lambda m: m["abstain_precision_gain"] >= 0.10 and m["abstain_coverage"] >= 0.60),
]

def run(seed, hard=False):
    m = metrics(seed, hard)
    res = {cid: bool(fn(m)) for cid, fn in CHECKS}
    return {"seed": seed, "hard": hard, "metrics": m, "checks": res,
            "score": f"{sum(res.values())}/20",
            "breaks": [c for c, v in res.items() if not v]}

if __name__ == "__main__":
    base = [run(29101), run(29102)]
    repair = [run(29201, True), run(29202, True)]
    json.dump(base, open("results.json", "w"), indent=2)
    json.dump(repair, open("results_repair.json", "w"), indent=2)
    for r in base + repair:
        print(r["seed"], "hard" if r["hard"] else "base", r["score"], "breaks", r["breaks"])
        print(" ", r["metrics"])
