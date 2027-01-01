<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->
# Holographic-flag-history-nb-world

Historical and optical study of flags across New Brunswick, Acadia, and the wider world—built for offline inspection and spatial/holographic presentation.

- **Status tags:** `REPORTED` (archival dates/blazons) · `TARGET` (holographic staging) · `SYNTHETIC` (cloth/parallax shaders)
- **Maintainer:** Jean-François Brisson (Fredericton, NB) · sparkainlpx.xyz

**For a 5-year-old:** A flag is a picture that tells a story. Touch the lion,
touch the ship, and the light shows you where the story travelled from.

**Pour un enfant de 5 ans :** Un drapeau est une image qui raconte une
histoire. Touche le lion, touche le bateau, et la lumière te montre d'où
l'histoire a voyagé.

## The attraction (concept + code)
A cultural holographic attraction: a flag floats in light (LED-fan / Pepper
ghost / phone AR first; volumetric last). Five layers peel open:
SEE -> SYMBOLS -> ORIGIN JOURNEY -> PEOPLES -> TODAY.
Identity AND consent: community stories are closed by default and open only
with cultural-authority consent. Score/sponsor never gates a story.
Bilingual EN/FR, audio description, high contrast, abstain-when-uncertain
("we don't know yet" beats a wrong story).

## New Brunswick, the first deep dive
- Name: Brunswick = Braunschweig. Named 1784 honouring George III,
  Duke/Elector of Brunswick-Lüneburg (House of Hanover, German dynastic roots).
- Lion: gold lion on red reflects BOTH England AND the Duchy of Brunswick
  (two gold lions on red). German-only is the misconception this exhibit corrects.
- Ship: ancient galley (lymphad) = shipping + shipbuilding (1868 reading);
  Loyalist arrival is a secondary reading.
- Dates: arms 26 May 1868 (Queen Victoria); flag proclaimed 24 Feb 1965.
- Peoples: Mi'kmaq, Wolastoqiyik, Passamaquoddy, Acadian, British/Loyalist,
  Scottish, Irish, German. Dynastic name/lion, many-peoples culture.
  Cultural authority belongs to communities; no endorsement claimed.

## All possible, ranked (efficiency)
1. Layered story + human guide (equal-budget winner in toy) — build first
2. Archive of rare flags + timeline frame-first
3. Carriers: guide characters per language/community (heterogeneity)
4. Variable geometry: interior hologram scale optimum, oversize hurts
5. Shallow museum federation (small gain), diversity floor (small here) — later
DROP for now: volumetric purchase, hologram-without-guide headline,
German-only lion story, any community story without consent.

## Scores (toy, synthetic visitors, breaks kept)
V1 base 14/20 + 12/20, repair 10/20 + 11/20 (planted-probability
consistency checks, superseded). V2 mechanistic upgrade: base 15/20 +
15/20, harder repair 14/20 + 14/20. U18 INV quarantined. Headline
audited down again: hologram-only vs text+guide at equal time is ~0
(U03 break all sets), guide+layers recall 0.67-0.69 under the 0.70 bar
(U01), NB dual-lion recall 0.57-0.59 under bar (U05) and German-only
misconception 0.22-0.31 over bar (U06) — the misconception is stubborn,
the guide and layers carry, not the gadget. Status-tag training,
cloth/parallax interior optima, scale-with-distance, latency, archive,
frame-first and mirror sensitivity hold in the toy. See UPGRADE_REPORT.md.
Creation: `python3 holographic.py` builds offline `hologram.html`
(canvas cloth+parallax, EN/FR, status chips, consent closed default,
reduced-motion, high-contrast, no network).

Classical toy simulation only. No claim about real visitors, learning,
museums or cultures. Zero external replication. Sources in SOURCES.md.
V3 repeat-anchor upgrade: base 15/20 + 15/20, harder repair 15/20 +
15/20. Repeat-anchor fixes dual-lion recall (0.72-0.76, German-only
0.13-0.18) but costs overall recall at equal time (gain -0.023 to
-0.009, V03/V04 breaks kept); hologram-only still ties text+guide
(V06 break); parity carriers load-bearing. See UPGRADE_V3_REPORT.md.
Run: `python3 upgrade_v3.py` · `python3 upgrade.py` · `python3 holographic.py` · open `hologram.html` (offline) or `game.html`.
