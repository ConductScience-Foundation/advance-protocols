"""Deterministic verification tests for advance-protocols."""

from __future__ import annotations

import json
import re
import unittest
from pathlib import Path

from protocols.ap_research_stroop_loader import load_analyzer


ROOT = Path(__file__).resolve().parent.parent


class TestAdvanceProtocols(unittest.TestCase):
    def test_version_matches_citation(self) -> None:
        version = (ROOT / "VERSION").read_text(encoding="utf-8").strip()
        citation = (ROOT / "CITATION.cff").read_text(encoding="utf-8")
        self.assertRegex(version, r"^\d+\.\d+\.\d+$")
        self.assertIn(f"version: {version}", citation)

    def test_stroop_analyzer_deterministic_sample(self) -> None:
        analyze_csv = load_analyzer()
        sample = ROOT / "protocols" / "ap-research-stroop" / "sample_trials.csv"
        result = analyze_csv(sample)

        cohort = result["cohort"]
        self.assertEqual(cohort["n_participants"], 3)
        self.assertEqual(cohort["total_trials"], 18)
        # SYN002 trial 3 (150ms) and SYN003 trial 5 (3400ms) are trimmed.
        self.assertEqual(cohort["trimmed_rt_trials"], 2)

        by_id = {p["participant_id"]: p for p in result["participants"]}
        # SYN001: congruent mean (520+540+530)/3 = 530; incongruent correct valid (680+700+720)/3 = 700 -> +170
        self.assertEqual(by_id["SYN001"]["congruent_mean_rt_ms"], 530.0)
        self.assertEqual(by_id["SYN001"]["incongruent_mean_rt_ms"], 700.0)
        self.assertEqual(by_id["SYN001"]["stroop_interference_ms"], 170.0)
        self.assertEqual(by_id["SYN001"]["incongruent_accuracy"], 0.75)

        # SYN002: congruent valid (480+500)/2 = 490; incongruent (620+640+660)/3 = 640 -> +150
        self.assertEqual(by_id["SYN002"]["congruent_mean_rt_ms"], 490.0)
        self.assertEqual(by_id["SYN002"]["incongruent_mean_rt_ms"], 640.0)
        self.assertEqual(by_id["SYN002"]["stroop_interference_ms"], 150.0)

        # SYN003: congruent (600+620)/2 = 610; incongruent valid (750+790)/2 = 770 -> +160
        self.assertEqual(by_id["SYN003"]["congruent_mean_rt_ms"], 610.0)
        self.assertEqual(by_id["SYN003"]["incongruent_mean_rt_ms"], 770.0)
        self.assertEqual(by_id["SYN003"]["stroop_interference_ms"], 160.0)

        self.assertEqual(cohort["mean_interference_ms"], 160.0)
        self.assertEqual(cohort["median_interference_ms"], 160.0)
        self.assertEqual(cohort["sd_interference_ms"], 10.0)

    def test_awards_ledger_schema_and_privacy(self) -> None:
        ledger_text = (ROOT / "ledger" / "awards.json").read_text(encoding="utf-8")
        data = json.loads(ledger_text)

        self.assertEqual(data["schema_version"], "0.1.0")
        self.assertGreaterEqual(len(data["awards"]), 2)

        allowed_statuses = {"completed", "offered", "active"}
        allowed_categories = {"apparatus", "software"}

        for award in data["awards"]:
            self.assertIn(award["status"], allowed_statuses)
            self.assertIn(award["category"], allowed_categories)
            self.assertIsInstance(award["naming_consent"], bool)
            if not award["naming_consent"]:
                self.assertNotRegex(award["school_label"], r"Freehold|West Senior|Carrillo")

        # Never leak personal emails or unconsented names in the ledger.
        self.assertNotIn("@", ledger_text)

    def test_zero_leakage_hygiene(self) -> None:
        banned_patterns = [
            r"C:\\Users",
            r"/Users/",
            r"tcapsstudent",
            r"carrillonao",
            r"Naomi Carrillo",
            r"West Senior",
            r"Freehold High School",
        ]
        for path in ROOT.rglob("*"):
            if not path.is_file():
                continue
            if ".git" in path.parts or "__pycache__" in path.parts:
                continue
            if path.name == "test_advance_protocols.py":
                continue
            content = path.read_text(encoding="utf-8", errors="ignore")
            for pattern in banned_patterns:
                self.assertNotRegex(
                    content,
                    re.compile(pattern, re.IGNORECASE),
                    f"Disallowed pattern {pattern!r} found in {path.relative_to(ROOT)}",
                )


if __name__ == "__main__":
    unittest.main()
