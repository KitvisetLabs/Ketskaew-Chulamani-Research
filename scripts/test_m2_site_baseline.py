"""Regression tests for evidence dictionary and missingness, using committed synthetic/missing inputs."""
import copy
import json
import unittest
from pathlib import Path
from validate_m2_site_baseline import assess

ROOT = Path(__file__).resolve().parents[1]
DIR = ROOT / "datasets" / "m2-site-baseline"
DICTIONARY = json.loads((DIR / "indicator_dictionary.json").read_text(encoding="utf-8"))
ROWS = [json.loads(line) for line in (DIR / "baseline_missing.jsonl").read_text(encoding="utf-8").splitlines()]
PROJECT_IDS = {json.loads(line)["record_id"] for line in (ROOT / "datasets" / "records.jsonl").read_text(encoding="utf-8").splitlines() if line}

class BaselineTests(unittest.TestCase):
    def test_current_missing_baseline(self):
        errors, counts = assess(DICTIONARY, ROWS, PROJECT_IDS)
        self.assertEqual(errors, [])
        self.assertEqual(counts["missing"], 14)
        self.assertEqual(counts["available"], 0)

    def test_missing_cannot_be_zero(self):
        rows = copy.deepcopy(ROWS)
        rows[0]["value"] = 0
        self.assertTrue(assess(DICTIONARY, rows, PROJECT_IDS)[0])

    def test_wrong_units_fails(self):
        rows = copy.deepcopy(ROWS)
        rows[0]["unit"] = "kg"
        self.assertTrue(assess(DICTIONARY, rows, PROJECT_IDS)[0])

    def test_fake_measurement_fails(self):
        rows = copy.deepcopy(ROWS)
        rows[0].update(value=0, status="available", evidence_kind="field_measurement")
        self.assertTrue(assess(DICTIONARY, rows, PROJECT_IDS)[0])

    def test_duplicate_and_missing_rows_fail(self):
        self.assertTrue(assess(DICTIONARY, ROWS + ROWS[:1], PROJECT_IDS)[0])
        self.assertTrue(assess(DICTIONARY, ROWS[:-1], PROJECT_IDS)[0])

    def test_unknown_source_record_fails(self):
        dictionary = copy.deepcopy(DICTIONARY)
        dictionary["indicators"][0]["project_record_ids"] = ["not-a-project-record"]
        self.assertTrue(assess(dictionary, ROWS, PROJECT_IDS)[0])

    def test_incomplete_attribution_fails(self):
        dictionary = copy.deepcopy(DICTIONARY)
        del dictionary["indicators"][0]["source_candidates"][0]["creator"]
        self.assertTrue(assess(dictionary, ROWS, PROJECT_IDS)[0])

if __name__ == "__main__":
    unittest.main()
