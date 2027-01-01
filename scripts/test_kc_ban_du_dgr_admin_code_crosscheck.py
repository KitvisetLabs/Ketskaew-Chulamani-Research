import unittest
from analyze_kc_ban_du_dgr_admin_code_crosscheck import fixture,evaluate
class Tests(unittest.TestCase):
    def test_counts(self):
        f=fixture()
        self.assertEqual(evaluate(f),f["expected"])
    def test_no_assignment(self):
        f=fixture()
        self.assertIsNone(evaluate(f)["actual_asset_matches"])
        self.assertTrue(all(v is None for v in f["actual_scope"].values()))
