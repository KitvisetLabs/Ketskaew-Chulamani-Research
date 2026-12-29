"""Regression tests for missingness, scope and synthetic water accounting."""
import copy
import json
import unittest
from validate_construction_prefeasibility import SHEET, M2, CSV, validate, water_fixture, csv_view_matches

DATA = json.loads(SHEET.read_text(encoding="utf-8"))
M2_ROWS = [json.loads(l) for l in M2.read_text(encoding="utf-8").splitlines() if l]
CSV_VIEW = CSV.read_text(encoding="utf-8")

class ConstructionFixtureTests(unittest.TestCase):
    def test_current_register(self):
        self.assertEqual(validate(DATA, M2_ROWS), [])
        self.assertEqual(len(DATA["inputs"]), 22)
        self.assertEqual(len(DATA["lanes"]), 8)

    def test_csv_view_matches(self):
        self.assertTrue(csv_view_matches(DATA, CSV_VIEW))
        self.assertFalse(csv_view_matches(DATA, CSV_VIEW.replace('"unknown"', '"verified"', 1)))

    def test_distinct_site(self):
        data = copy.deepcopy(DATA)
        data["site"]["proposal_area"] = "Na Pho, Buri Ram"
        self.assertTrue(validate(data, M2_ROWS))

    def test_unknown_is_not_zero(self):
        data = copy.deepcopy(DATA)
        data["inputs"][0]["actual_value"] = 0
        self.assertTrue(validate(data, M2_ROWS))

    def test_m2_missing_snapshot(self):
        m2 = copy.deepcopy(M2_ROWS)
        m2[0]["value"] = 0
        self.assertTrue(validate(DATA, m2))

    def test_canonical_and_lane_coverage(self):
        data = copy.deepcopy(DATA)
        data["forms"].pop()
        data["lanes"].pop()
        self.assertTrue(validate(data, M2_ROWS))

    def test_recirculation_does_not_equal_makeup(self):
        out = water_fixture(DATA["scenarios"][0])
        self.assertEqual(out["gross_recirculation_l_day"], 4800)
        self.assertEqual(out["makeup_requirement_l_day"], 135)
        self.assertEqual(out["shortfall_l_day"], 85)

    def test_surplus_and_storage(self):
        out = water_fixture(DATA["scenarios"][1])
        self.assertEqual(out["makeup_requirement_l_day"], 120)
        self.assertEqual(out["surplus_l_day"], 30)

    def test_invalid_negative_or_actual_claim(self):
        for bad in (dict(DATA["scenarios"][0], leak_l_day=-1),
                    dict(DATA["scenarios"][0], operating_min_day=1441),
                    dict(DATA["scenarios"][0], status="measured")):
            with self.subTest(bad=bad), self.assertRaises(ValueError):
                water_fixture(bad)

    def test_source_attribution_required(self):
        data = copy.deepcopy(DATA)
        del data["inputs"][0]["sources"][0]["creator"]
        self.assertTrue(validate(data, M2_ROWS))

if __name__ == "__main__":
    unittest.main()
