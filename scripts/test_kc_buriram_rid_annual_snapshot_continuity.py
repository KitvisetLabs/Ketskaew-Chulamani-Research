import unittest
from analyze_kc_buriram_rid_annual_snapshot_continuity import fixture,evaluate
class Tests(unittest.TestCase):
    def test_counts(self):
        f=fixture()
        self.assertEqual(evaluate(f),f["expected"])
    def test_unknown(self):
        f=fixture()
        self.assertTrue(all(v is None for v in f["actual_scope"].values()))
        self.assertIsNone(evaluate(f)["asset_identity"])
