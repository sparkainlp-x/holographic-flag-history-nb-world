<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->
# Upgrade V3 report (core first)
5yo EN: Say the lion story twice and people remember the lion, but
there is less time for the other flags.
5yo FR : Raconte le lion deux fois, on retient le lion, mais il reste
moins de temps pour les autres drapeaux.

## Core finding, headline audited down
Repeat-anchor fixes the stubborn dual-lion misconception in the toy
(lion recall 0.72-0.76, German-only rate 0.13-0.18, V01/V02 pass in all
4 seed sets) but at equal time it costs overall recall: repeat recall
0.65-0.67 under the 0.70 bar (V03 break 4/4) and repeat gain vs
guide+layers is negative, -0.023 to -0.009 (V04 break 4/4). Trade-off,
not free lunch: use repeat-anchor only when correcting the lion is the
goal of that visit. Hologram-only still ties text+guide at equal time
(-0.007 to +0.010, V06 break 4/4): DROP hologram-without-guide headline,
again. Status-tag trained accuracy 0.67-0.75 stays under the 0.75 bar
(V07 break 4/4) although training gain is large (+0.22 to +0.25, V08).
Abstention gain 0.03-0.06 under the 0.10 bar (V20 break 4/4).
Scores: base 15/20 + 15/20 (seeds 30301, 30302), harder repair
15/20 + 15/20 (30401, 30402). Bars frozen before run
(PREREG_V3_UPGRADE.md, sha in PREREG_V3.sha256), never moved.
V18 consent leakage is a construction invariant, quarantined.

## What holds in the toy
Layers beat plaque (+0.12 to +0.14). Archive rare-flag gain is large
(+0.42 to +0.44) but partly construction: archive raises both reach
and logit in the model, disclosed, not independent evidence.
Frame-first timeline gain +0.06 to +0.10. Carriers help the French
subgroup directly (+0.12 to +0.14) and audio description helps the
audio subgroup (+0.16 to +0.18): parity carriers are load-bearing.
Variable geometry: distance-matched scale +0.06 to +0.08, cloth and
parallax interior optima hold, latency 300 ms costs 0.27-0.33, mirror
sign-flip costs 0.21-0.32. Null guessing stays at chance.

## Efficiency ranking (equal time, measured gain)
1. Guide + layers on cheap light (LED fan / Pepper ghost / phone AR)
2. Parity carriers: language guides + audio description
3. Archive + diversity floor for rare flags (floor rare gain
   +0.10 to +0.14); inflow control, because uncontrolled new-flag
   inflow costs rare recall 0.35-0.38 in the toy
4. Frame-first timeline, status-tag training inside the visit
5. Repeat-anchor, targeted only (lion correction, coverage cost)
6. Distance-matched scale, interior cloth/parallax, low latency
DROP: hologram-only headline, deep federation extra (-0.003 to +0.025,
small), shallow federation as modelled (+0.003 to +0.031, small),
volumetric purchase first, German-only lion story, any community
story without cultural-authority consent.

## Breakdown
Previous mechanisms re-checked: gate, archive, carriers, floor,
frame-first, interior optima, sign-flip, federation, inflow,
common-meaning anchors, abstention. Outside box: the flag as a shared
meaning variable only works when anchors are repeated with consent;
repetition is a budget choice, not magic. Next falsifiable step: a
real consented pilot, guide+layers vs plaque vs hologram-only at equal
time, with a repeat-anchor arm for the lion and a status-tag sorting
task; or an external replicator on sealed seeds. Classical toy only,
synthetic visitors, no claim about real visitors, learning, museums
or cultures. Zero external replication.

## Scores appendix
Base 30301: 15/20, breaks V03 V04 V06 V07 V20.
Base 30302: 15/20, breaks V03 V04 V06 V07 V20.
Repair 30401: 15/20, breaks V03 V04 V06 V07 V20.
Repair 30402: 15/20, breaks V03 V04 V06 V07 V20.
Full metrics in results_v3.json and results_v3_repair.json.
Run: `python3 upgrade_v3.py`.
