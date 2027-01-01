<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->
# Preregistration — frozen before run

Classical toy simulation of a cultural holographic flag-history attraction.
Synthetic visitors only. No claim about real visitors, learning, museums,
cultures, or history beyond the sourced New Brunswick facts in SOURCES.md.
Bars never moved after run. Breaks kept and pinned.

Seed sets (fresh, disjoint): base 29101, 29102. Harder repair: 29201, 29202
(more confusion, more noise, same bars). N=400 synthetic visitors per set.

Checks (bar):
- C01 layered hologram recall >= 0.70
- C02 layered beats flat plaque by >= 0.10
- C03 layered beats flat plaque by >= 0.18 (strong headline)
- C04 NB German-name origin recall >= 0.75
- C05 NB lion dual-origin (England AND Brunswick) recall >= 0.70
- C06 NB ship = shipping + shipbuilding recall >= 0.70
- C07 timeline ordering (1784 < 1868 < 1965) accuracy >= 0.80
- C08 EN/FR parity gap <= 0.03
- C09 audio-description mode within 0.05 of visual mode
- C10 consent-gate leakage == 0 (INV, quarantined from ranking)
- C11 archive restores rare-flag recall gain >= 0.15
- C12 carriers gain under heterogeneity >= 0.05
- C13 diversity floor gain >= 0.05
- C14 variable-geometry interior optimum beats both extremes by >= 0.05
- C15 shallow museum federation gain >= 0.10
- C16 frame-first (timeline frame before symbols) gain >= 0.05
- C17 sign-flip: mirrored flag identification drop >= 0.15
- C18 equal-budget: hologram beats text+guide by >= 0.08
- C19 null shuffled labels accuracy <= 0.20
- C20 abstain-when-uncertain precision gain >= 0.10 at coverage >= 0.60

Adversarial: similar-flag confusion (vertical tricolours), German-only lion
misconception, shuffled labels, mirrored flags. Null/equal-budget included.
Efficiency ranking by gain/cost; small gains dropped.
