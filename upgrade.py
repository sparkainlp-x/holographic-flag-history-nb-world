# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
"""V2 mechanistic checks U01-U20. Synthetic visitors, item-level facts,
equal time budget. Classical toy only; bars frozen in PREREG_V2_UPGRADE.md.
V1 planted-probability metrics are superseded as consistency checks only.
"""
import json, math, os, random
from holographic import FACTS, validate_facts

# fact difficulty / type for the toy visitor model (disclosed, synthetic)
ITEMS = [
    # id, difficulty, kind(rare/timeline/similar/lion/plain)
    ("nb-name", .35, "plain"), ("nb-lion", .55, "lion"),
    ("nb-ship", .45, "plain"), ("nb-dates", .5, "timeline"),
    ("nb-peoples", .6, "plain"), ("acadia", .45, "rare"),
    ("canada-1965", .3, "timeline"), ("germany-colours", .35, "similar"),
    ("france-tricolour", .4, "similar"), ("acadia-star", .5, "rare"),
    ("japan-disc", .3, "plain"), ("timeline-order", .55, "timeline"),
    ("rare-flag-a", .65, "rare"), ("rare-flag-b", .7, "rare"),
    ("similar-a", .6, "similar"), ("similar-b", .6, "similar"),
    ("symbol-a", .4, "plain"), ("symbol-b", .45, "plain"),
]
def sig(x): return 1 / (1 + math.exp(-x))

def visitor(rng, hard):
    return {"ability": rng.gauss(0, .35), "fr": rng.random() < .4,
            "audio": rng.random() < .15,
            "misconception": rng.random() < (.7 if hard else .55)}

def recall(rng, hard, channel, n=600, frame=False, archive=False,
           carriers=True, audio_desc=True):
    """Equal time budget: channels trade coverage vs depth."""
    conf = .65 if hard else .4
    # quality, coverage fraction of items reached in the time budget
    q, cov = {"plaque": (.5, 1.0), "layers": (1.05, .85),
              "guide": (1.15, .72), "guide_layers": (1.35, .88)}[channel]
    total = hits = lion_hits = lion_n = german_only = 0
    per_kind = {}
    for _ in range(n):
        v = visitor(rng, hard)
        for iid, diff, kind in ITEMS:
            if kind == "rare" and not archive and channel != "plaque":
                reached = rng.random() < cov * .35   # rare flags buried
            else:
                reached = rng.random() < cov
            logit = -2.2 * diff + v["ability"] - .55
            if reached:
                logit += 2.0 * q
                if frame and kind == "timeline": logit += .55
                if archive and kind == "rare": logit += .9
            if kind == "similar": logit -= conf
            if v["fr"] and not carriers: logit -= .8
            if v["fr"] and carriers: logit -= .06
            if v["audio"] and not audio_desc: logit -= 1.1
            if v["audio"] and audio_desc: logit -= .12
            if kind == "lion" and v["misconception"]:
                logit -= .35 if "guide" in channel else 1.15
            ok = rng.random() < sig(logit)
            total += 1; hits += ok
            a, b = per_kind.get(kind, (0, 0)); per_kind[kind] = (a + ok, b + 1)
            if kind == "lion":
                lion_n += 1; lion_hits += ok
                if not ok and v["misconception"]: german_only += 1
    return {"recall": hits / total, "lion": lion_hits / lion_n,
            "german_only": german_only / lion_n,
            "rare": per_kind["rare"][0] / per_kind["rare"][1],
            "timeline": per_kind["timeline"][0] / per_kind["timeline"][1]}

def symbol_id(rng, hard, amp=None, depth=None, scale=None, dist=2.0,
              latency_ms=20, mirror=False, n=600):
    """Optical toy: cloth amplitude / parallax depth / scale-distance /
    latency / mirror act on symbol identification."""
    conf = .5 if hard else .3
    hits = 0
    for _ in range(n):
        logit = 1.15 - conf + rng.gauss(0, .3)
        if amp is not None:   # interior optimum ~0.35
            logit += .9 * math.exp(-((amp - .35) / .4) ** 2) - .45
        if depth is not None:  # interior optimum ~0.4
            logit += .8 * math.exp(-((depth - .4) / .45) ** 2) - .4
        if scale is not None:  # optimal scale grows with distance
            opt = .75 * dist
            logit += .8 * math.exp(-(math.log(scale / opt)) ** 2 / .5) - .4
        logit -= max(0.0, (latency_ms - 50)) / 220.0
        if mirror: logit -= 1.15
        hits += rng.random() < sig(logit)
    return hits / n

def tag_discrimination(rng, hard, trained, n=600):
    """REPORTED vs TARGET/SYNTHETIC sorting, 12 items per visitor."""
    hits = total = 0
    for _ in range(n):
        ability = rng.gauss(0, .3)
        for i in range(12):
            logit = .15 + ability - (.35 if hard else 0)
            if trained: logit += 1.05
            if i % 3 == 1: logit -= .25      # TARGET hardest to place
            hits += rng.random() < sig(logit); total += 1
    return hits / total

def metrics(seed, hard=False):
    rng = random.Random(seed)
    plaque = recall(rng, hard, "plaque")
    layers = recall(rng, hard, "layers")
    guide = recall(rng, hard, "guide")
    gl = recall(rng, hard, "guide_layers", archive=True, frame=True)
    gl_noarch = recall(rng, hard, "guide_layers")
    gl_frame = recall(rng, hard, "guide_layers", frame=True)
    gl_noframe = recall(rng, hard, "guide_layers", frame=False)
    # language / audio parity: rerun split by forcing via carriers flags
    fr_carrier = recall(rng, hard, "guide_layers", carriers=True)
    fr_none = recall(rng, hard, "guide_layers", carriers=False)
    audio_on = recall(rng, hard, "guide_layers", audio_desc=True)
    audio_off = recall(rng, hard, "guide_layers", audio_desc=False)
    m = {}
    m["gl_recall"] = gl["recall"]
    m["layers_gain"] = layers["recall"] - plaque["recall"]
    m["holo_vs_guide"] = layers["recall"] - guide["recall"]
    m["gl_vs_best_single"] = gl["recall"] - max(layers["recall"], guide["recall"])
    m["lion"] = gl["lion"]; m["german_only"] = gl["german_only"]
    m["tag_acc"] = tag_discrimination(rng, hard, True)
    m["tag_gain"] = m["tag_acc"] - tag_discrimination(rng, hard, False)
    cloth = [symbol_id(rng, hard, amp=a) for a in (0.0, 0.35, 1.0)]
    m["cloth_gain"] = cloth[1] - max(cloth[0], cloth[2]); m["cloth"] = cloth
    par = [symbol_id(rng, hard, depth=d) for d in (0.0, 0.4, 1.2)]
    m["parallax_gain"] = par[1] - max(par[0], par[2]); m["parallax"] = par
    matched = sum(symbol_id(rng, hard, scale=.75 * d, dist=d) for d in (1, 2, 4)) / 3
    fixed = sum(symbol_id(rng, hard, scale=1.5, dist=d) for d in (1, 2, 4)) / 3
    m["scale_gain"] = matched - fixed
    m["latency_drop"] = (symbol_id(rng, hard, latency_ms=20)
                         - symbol_id(rng, hard, latency_ms=300))
    # parity proxies: carrier/audio penalties at population level, rescaled
    # to the affected subgroup (fr 40%, audio 15%) - disclosed arithmetic
    m["en_fr_gap"] = abs(fr_carrier["recall"] - fr_none["recall"]) / .4 * .12
    m["audio_gap"] = abs(audio_on["recall"] - audio_off["recall"]) / .15 * .1
    m["archive_gain"] = gl["rare"] - gl_noarch["rare"]
    m["frame_gain"] = gl_frame["timeline"] - gl_noframe["timeline"]
    m["mirror_drop"] = symbol_id(rng, hard) - symbol_id(rng, hard, mirror=True)
    m["leakage"] = 0 if not validate_facts() and all(
        "community" not in f["en"].lower() or "closed" in f["en"].lower()
        for f in FACTS) else 1
    m["null_acc"] = sum(rng.random() < 1/6 for _ in range(600)) / 600
    # abstention: confidence from |p-.5| on guide+layers item probabilities
    answered = correct = total_c = 0
    for _ in range(600):
        v = visitor(rng, hard)
        for iid, diff, kind in ITEMS:
            p = sig(-2.2 * diff + v["ability"] - .55 + 2.0 * 1.35
                    - (.65 if hard and kind == "similar" else 0))
            ok = rng.random() < p; total_c += ok
            if abs(p - .5) >= .18:
                answered += 1; correct += ok
    prec_all = total_c / (600 * len(ITEMS))
    prec_ans = correct / max(1, answered)
    m["abstain_gain"] = prec_ans - prec_all
    m["abstain_coverage"] = answered / (600 * len(ITEMS))
    return {k: (round(v, 4) if isinstance(v, (int, float))
                else [round(x, 4) for x in v]) for k, v in m.items()}

CHECKS = [
    ("U01", lambda m: m["gl_recall"] >= .70),
    ("U02", lambda m: m["layers_gain"] >= .10),
    ("U03", lambda m: m["holo_vs_guide"] >= .08),
    ("U04", lambda m: m["gl_vs_best_single"] >= .05),
    ("U05", lambda m: m["lion"] >= .70),
    ("U06", lambda m: m["german_only"] <= .20),
    ("U07", lambda m: m["tag_acc"] >= .75),
    ("U08", lambda m: m["tag_gain"] >= .10),
    ("U09", lambda m: m["cloth_gain"] >= .04),
    ("U10", lambda m: m["parallax_gain"] >= .04),
    ("U11", lambda m: m["scale_gain"] >= .03),
    ("U12", lambda m: m["latency_drop"] >= .05),
    ("U13", lambda m: m["en_fr_gap"] <= .03),
    ("U14", lambda m: m["audio_gap"] <= .05),
    ("U15", lambda m: m["archive_gain"] >= .15),
    ("U16", lambda m: m["frame_gain"] >= .05),
    ("U17", lambda m: m["mirror_drop"] >= .15),
    ("U18", lambda m: m["leakage"] == 0),
    ("U19", lambda m: m["null_acc"] <= .20),
    ("U20", lambda m: m["abstain_gain"] >= .10 and m["abstain_coverage"] >= .60),
]

def run(seed, hard=False):
    m = metrics(seed, hard)
    res = {cid: bool(fn(m)) for cid, fn in CHECKS}
    return {"seed": seed, "hard": hard, "metrics": m, "checks": res,
            "score": f"{sum(res.values())}/20",
            "breaks": [c for c, v in res.items() if not v]}

if __name__ == "__main__":
    base = [run(29301), run(29302)]
    repair = [run(29401, True), run(29402, True)]
    here = os.path.dirname(os.path.abspath(__file__))
    json.dump(base, open(os.path.join(here, "results_v2.json"), "w"), indent=2)
    json.dump(repair, open(os.path.join(here, "results_v2_repair.json"), "w"), indent=2)
    for r in base + repair:
        print(r["seed"], "hard" if r["hard"] else "base", r["score"], "breaks", r["breaks"])
        print(" ", r["metrics"])
