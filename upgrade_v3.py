# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
"""V3 checks V01-V20. Synthetic visitors, equal time budget, classical
toy only. Bars frozen in PREREG_V3_UPGRADE.md before this run.
Repeat-anchor / spaced revisit attack the V2 dual-lion breaks; parity is
measured on the affected subgroups; federation, diversity floor and
inflow are measured for the efficiency ranking.
"""
import json, math, os, random
from holographic import FACTS, validate_facts
from upgrade import ITEMS, sig, symbol_id, tag_discrimination, visitor

CHANNELS = {  # quality, coverage of items reached in the time budget
    "plaque": (.5, 1.0), "layers": (1.05, .85), "guide": (1.15, .72),
    "guide_layers": (1.35, .88),
    # repeat-anchor spends time revisiting the lion: coverage drops
    "guide_layers_repeat": (1.35, .82),
}

def recall3(rng, hard, channel, n=600, frame=False, archive=False,
            carriers=True, audio_desc=True, federation=0, floor=False,
            inflow=0.0):
    conf = .65 if hard else .4
    q, cov = CHANNELS[channel]
    repeat = channel.endswith("_repeat")
    agg = {}
    def add(key, ok):
        a, b = agg.get(key, (0, 0)); agg[key] = (a + ok, b + 1)
    german_only = lion_n = 0
    for _ in range(n):
        v = visitor(rng, hard)
        for iid, diff, kind in ITEMS:
            reach_p = cov
            if kind == "rare" and not archive and channel != "plaque":
                reach_p = cov * (.6 if floor else .35)
            if inflow and kind == "rare":
                reach_p *= max(.2, 1 - inflow)  # new flags crowd the visit
            reached = rng.random() < reach_p
            logit = -2.2 * diff + v["ability"] - .55
            if reached:
                logit += 2.0 * q
                if frame and kind == "timeline": logit += .55
                if archive and kind == "rare": logit += .9
                if federation and kind == "rare":
                    logit += .45 if federation == 1 else .55  # shallow/deep
                if repeat and kind == "lion": logit += 1.15
                if repeat and kind == "timeline": logit += .25
            if kind == "similar": logit -= conf
            if v["fr"]: logit -= .06 if carriers else .8
            if v["audio"]: logit -= .12 if audio_desc else 1.1
            if kind == "lion" and v["misconception"]:
                logit -= .35 if "guide" in channel else 1.15
                if repeat and reached: logit += .55  # anchor vs misconception
            ok = rng.random() < sig(logit)
            add("recall", ok); add(kind, ok)
            if v["fr"]: add("fr", ok)
            if v["audio"]: add("audio", ok)
            if kind == "lion":
                lion_n += 1
                if not ok and v["misconception"]: german_only += 1
    out = {k: a / b for k, (a, b) in agg.items()}
    out["german_only"] = german_only / lion_n
    return out

def metrics(seed, hard=False):
    rng = random.Random(seed)
    plaque = recall3(rng, hard, "plaque")
    layers = recall3(rng, hard, "layers")
    guide = recall3(rng, hard, "guide")
    gl = recall3(rng, hard, "guide_layers", archive=True, frame=True)
    rep = recall3(rng, hard, "guide_layers_repeat", archive=True, frame=True)
    gl_noarch = recall3(rng, hard, "guide_layers", frame=True)
    gl_noframe = recall3(rng, hard, "guide_layers", archive=True)
    carriers_on = recall3(rng, hard, "guide_layers_repeat", archive=True, frame=True)
    carriers_off = recall3(rng, hard, "guide_layers_repeat", archive=True,
                           frame=True, carriers=False)
    audio_on = recall3(rng, hard, "guide_layers_repeat", archive=True, frame=True)
    audio_off = recall3(rng, hard, "guide_layers_repeat", archive=True,
                        frame=True, audio_desc=False)
    fed_shallow = recall3(rng, hard, "guide_layers", frame=True, federation=1)
    fed_deep = recall3(rng, hard, "guide_layers", frame=True, federation=2)
    floor_on = recall3(rng, hard, "guide_layers", frame=True, floor=True)
    floor_off = recall3(rng, hard, "guide_layers", frame=True)
    inflow_hi = recall3(rng, hard, "guide_layers", archive=True, frame=True,
                        inflow=.6)
    m = {}
    m["repeat_lion"] = rep["lion"]; m["german_only"] = rep["german_only"]
    m["repeat_recall"] = rep["recall"]
    m["repeat_gain"] = rep["recall"] - gl["recall"]
    m["layers_gain"] = layers["recall"] - plaque["recall"]
    m["holo_vs_guide"] = layers["recall"] - guide["recall"]
    m["tag_acc"] = tag_discrimination(rng, hard, True)
    m["tag_gain"] = m["tag_acc"] - tag_discrimination(rng, hard, False)
    m["archive_gain"] = gl["rare"] - gl_noarch["rare"]
    m["frame_gain"] = gl["timeline"] - gl_noframe["timeline"]
    m["carriers_fr_gain"] = carriers_on["fr"] - carriers_off["fr"]
    m["audio_gain"] = audio_on["audio"] - audio_off["audio"]
    matched = sum(symbol_id(rng, hard, scale=.75 * d, dist=d) for d in (1, 2, 4)) / 3
    fixed = sum(symbol_id(rng, hard, scale=1.5, dist=d) for d in (1, 2, 4)) / 3
    m["scale_gain"] = matched - fixed
    cloth = [symbol_id(rng, hard, amp=a) for a in (0.0, 0.35, 1.0)]
    m["cloth_gain"] = cloth[1] - max(cloth[0], cloth[2])
    par = [symbol_id(rng, hard, depth=d) for d in (0.0, 0.4, 1.2)]
    m["parallax_gain"] = par[1] - max(par[0], par[2])
    m["latency_drop"] = (symbol_id(rng, hard, latency_ms=20)
                         - symbol_id(rng, hard, latency_ms=300))
    m["mirror_drop"] = symbol_id(rng, hard) - symbol_id(rng, hard, mirror=True)
    m["leakage"] = 0 if not validate_facts() and all(
        "community" not in f["en"].lower() or "closed" in f["en"].lower()
        for f in FACTS) else 1
    m["null_acc"] = sum(rng.random() < 1/6 for _ in range(600)) / 600
    answered = correct = total_c = 0
    for _ in range(600):
        v = visitor(rng, hard)
        for iid, diff, kind in ITEMS:
            p = sig(-2.2 * diff + v["ability"] - .55 + 2.0 * 1.35
                    - (.65 if hard and kind == "similar" else 0))
            ok = rng.random() < p; total_c += ok
            if abs(p - .5) >= .18:
                answered += 1; correct += ok
    m["abstain_gain"] = correct / max(1, answered) - total_c / (600 * len(ITEMS))
    m["abstain_coverage"] = answered / (600 * len(ITEMS))
    # efficiency-ranking extras (not checks)
    m["federation_shallow_rare_gain"] = fed_shallow["rare"] - gl_noarch["rare"]
    m["federation_deep_extra"] = fed_deep["rare"] - fed_shallow["rare"]
    m["floor_rare_gain"] = floor_on["rare"] - floor_off["rare"]
    m["inflow_rare_cost"] = gl["rare"] - inflow_hi["rare"]
    return {k: round(v, 4) for k, v in m.items()}

CHECKS = [
    ("V01", lambda m: m["repeat_lion"] >= .70),
    ("V02", lambda m: m["german_only"] <= .20),
    ("V03", lambda m: m["repeat_recall"] >= .70),
    ("V04", lambda m: m["repeat_gain"] >= .02),
    ("V05", lambda m: m["layers_gain"] >= .10),
    ("V06", lambda m: m["holo_vs_guide"] >= .08),
    ("V07", lambda m: m["tag_acc"] >= .75),
    ("V08", lambda m: m["tag_gain"] >= .10),
    ("V09", lambda m: m["archive_gain"] >= .15),
    ("V10", lambda m: m["frame_gain"] >= .05),
    ("V11", lambda m: m["carriers_fr_gain"] >= .10),
    ("V12", lambda m: m["audio_gain"] >= .10),
    ("V13", lambda m: m["scale_gain"] >= .03),
    ("V14", lambda m: m["cloth_gain"] >= .04),
    ("V15", lambda m: m["parallax_gain"] >= .04),
    ("V16", lambda m: m["latency_drop"] >= .05),
    ("V17", lambda m: m["mirror_drop"] >= .15),
    ("V18", lambda m: m["leakage"] == 0),
    ("V19", lambda m: m["null_acc"] <= .20),
    ("V20", lambda m: m["abstain_gain"] >= .10 and m["abstain_coverage"] >= .60),
]

def run(seed, hard=False):
    m = metrics(seed, hard)
    res = {cid: bool(fn(m)) for cid, fn in CHECKS}
    return {"seed": seed, "hard": hard, "metrics": m, "checks": res,
            "score": f"{sum(res.values())}/20",
            "breaks": [c for c, v in res.items() if not v]}

if __name__ == "__main__":
    base = [run(30301), run(30302)]
    repair = [run(30401, True), run(30402, True)]
    here = os.path.dirname(os.path.abspath(__file__))
    json.dump(base, open(os.path.join(here, "results_v3.json"), "w"), indent=2)
    json.dump(repair, open(os.path.join(here, "results_v3_repair.json"), "w"), indent=2)
    for r in base + repair:
        print(r["seed"], "hard" if r["hard"] else "base", r["score"], "breaks", r["breaks"])
        print(" ", r["metrics"])
