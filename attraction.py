# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
"""Holographic flag-history attraction engine (classical toy).

Layers per flag: SEE -> SYMBOLS -> ORIGIN JOURNEY -> PEOPLES -> TODAY.
Identity AND consent: community/cultural stories are closed by default;
only public, sourced layers open without a cultural-authority consent flag.
Score/sponsor never gates a story.
"""
import json, os

FLAGS = [
    {"id": "new-brunswick", "name_en": "New Brunswick", "name_fr": "Nouveau-Brunswick",
     "symbols": ["gold lion on red", "ancient galley (lymphad)"],
     "origin": "Named 1784 for George III, Duke/Elector of Brunswick-Luneburg (Braunschweig)",
     "timeline": [[1784, "colony named"], [1868, "arms by royal warrant 26 May"], [1965, "flag proclaimed 24 Feb"]],
     "peoples_public": ["Mi'kmaq", "Wolastoqiyik", "Passamaquoddy", "Acadian", "British/Loyalist", "Scottish", "Irish", "German"],
     "consent_layers": ["community stories: closed until cultural authority consents"]},
    {"id": "canada", "name_en": "Canada", "name_fr": "Canada", "symbols": ["maple leaf"],
     "origin": "Maple leaf flag adopted 1965", "timeline": [[1965, "flag adopted"]],
     "peoples_public": [], "consent_layers": ["community stories: closed until consent"]},
    {"id": "acadia", "name_en": "Acadia", "name_fr": "Acadie", "symbols": ["blue white red", "gold star"],
     "origin": "Acadian flag adopted 1884 at Miscouche", "timeline": [[1884, "flag adopted"]],
     "peoples_public": ["Acadian"], "consent_layers": ["community stories: closed until consent"]},
    {"id": "germany", "name_en": "Germany", "name_fr": "Allemagne", "symbols": ["black red gold"],
     "origin": "Black-red-gold from 19th-century democratic movements", "timeline": [[1848, "Frankfurt parliament"], [1949, "Basic Law"]],
     "peoples_public": [], "consent_layers": []},
    {"id": "france", "name_en": "France", "name_fr": "France", "symbols": ["blue white red vertical"],
     "origin": "Tricolour from Revolutionary era", "timeline": [[1794, "tricolour form"]],
     "peoples_public": [], "consent_layers": []},
    {"id": "japan", "name_en": "Japan", "name_fr": "Japon", "symbols": ["red disc on white"],
     "origin": "Hinomaru, sun disc", "timeline": [[1999, "official by law"]],
     "peoples_public": [], "consent_layers": []},
]

def open_layers(flag, consent=False):
    layers = ["SEE", "SYMBOLS", "ORIGIN JOURNEY", "PEOPLES (public names only)", "TODAY"]
    if consent:
        layers += flag.get("consent_layers", [])
    return layers  # closed by default: consent layers absent without consent

def nb_story():
    return {
        "name": "Brunswick = Braunschweig; named 1784 honouring George III, Duke/Elector of Brunswick-Luneburg",
        "lion": "Gold lion on red reflects BOTH England (three gold lions) AND the Duchy of Brunswick (two gold lions on red) - not German-only",
        "ship": "Ancient galley (lymphad): shipping + shipbuilding when arms granted 1868; Loyalist arrival is a secondary reading",
        "dates": "Arms 26 May 1868 (Queen Victoria royal warrant); flag proclaimed 24 Feb 1965, first hoisted 25 Mar 1965",
        "peoples": "Mi'kmaq, Wolastoqiyik, Passamaquoddy, Acadian, British/Loyalist, Scottish, Irish, German - name/lion are dynastic heritage, culture is many peoples",
        "authority": "Cultural authority belongs to communities; no endorsement claimed; community stories closed by default",
    }

if __name__ == "__main__":
    print(json.dumps({"flags": [f["id"] for f in FLAGS], "nb": nb_story(),
                      "nb_layers_no_consent": open_layers(FLAGS[0])}, indent=2, ensure_ascii=False))
