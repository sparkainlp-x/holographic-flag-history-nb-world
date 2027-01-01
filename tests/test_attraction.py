# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from attraction import FLAGS, open_layers, nb_story
def test_consent_closed_default():
    assert not any("community stories" in l for l in open_layers(FLAGS[0]))
def test_nb_dual_lion():
    assert "BOTH" in nb_story()["lion"]
def test_timeline_order():
    years=[y for y,_ in FLAGS[0]["timeline"]]; assert years==sorted(years)
if __name__=="__main__":
    test_consent_closed_default(); test_nb_dual_lion(); test_timeline_order(); print("3/3 ok")
