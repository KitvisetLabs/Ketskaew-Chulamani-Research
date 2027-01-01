import unittest
from analyze_kc_na_pho_municipal_water_activity_scope import fixture,evaluate
class Tests(unittest.TestCase):
    def test_counts(self):
        f=fixture()
        self.assertEqual(evaluate(f),f["expected"])
    def test_unknown(self):
        f=fixture()
        self.assertTrue(all(v is None for v in f["actual_scope"].values()))
        self.assertIsNone(evaluate(f)["site_supply"])
        self.assertTrue(all(r["asset_id"] is None for r in f["rows"]))
