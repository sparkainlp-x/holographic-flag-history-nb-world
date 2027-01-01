# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
import os, sys, unittest
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from upgrade_v3 import CHECKS, run

class TestV3(unittest.TestCase):
    def test_twenty_checks(self):
        self.assertEqual(len(CHECKS), 20)
    def test_run_shape_and_leakage(self):
        r = run(30301)
        self.assertEqual(r["metrics"]["leakage"], 0)
        self.assertTrue(r["score"].endswith("/20"))
    def test_repeat_lion_beats_german_only(self):
        m = run(30302)["metrics"]
        self.assertGreater(m["repeat_lion"], m["german_only"])

if __name__ == "__main__":
    unittest.main()
