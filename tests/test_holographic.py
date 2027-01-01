# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from holographic import FACTS, STATUS_TAGS, build_html, validate_facts

def test_status_tags_valid():
    assert validate_facts() == []
    assert {f["status"] for f in FACTS} == set(STATUS_TAGS)

def test_reported_has_source():
    assert all(f["source"] for f in FACTS if f["status"] == "REPORTED")

def test_html_offline_and_consent():
    html = build_html()
    assert "http://" not in html and "https://" not in html
    assert "REPORTED" in html and "TARGET" in html and "SYNTHETIC" in html
    assert "closed by default" in html
    assert "Reduced motion" in html and "canvas" in html

if __name__ == "__main__":
    test_status_tags_valid(); test_reported_has_source()
    test_html_offline_and_consent(); print("3/3 ok")
