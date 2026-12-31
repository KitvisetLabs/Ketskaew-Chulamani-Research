import unittest
from analyze_kc_ban_du_2021_local_dredging_scope import fixture,evaluate
class Tests(unittest.TestCase):
    def test_counts(self):
        f=fixture()
        self.assertEqual(evaluate(f),f["expected"])
    def test_unknowns(self):
        f=fixture()
        for r in f["observed"]:
            for k in ("contract_id","completed","capacity_m3"): self.assertIsNone(r[k])
        self.assertTrue(all(v is None for v in f["actual_scope"].values()))
