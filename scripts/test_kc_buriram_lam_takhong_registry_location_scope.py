import unittest
from analyze_kc_buriram_lam_takhong_registry_location_scope import fixture,evaluate
class Tests(unittest.TestCase):
    def test_counts(self):
        f=fixture()
        self.assertEqual(evaluate(f),f["expected"])
    def test_unknown(self):
        f=fixture()
        self.assertTrue(all(v is None for v in f["actual_scope"].values()))
        self.assertIsNone(evaluate(f)["actual_asset_id"])
