import unittest
from analyze_kc_ban_du_rid_cross_date_completion_scope import cases,evaluate
class TestFixture(unittest.TestCase):
    def test_cases(self):
        for r in cases():
            with self.subTest(case=r["id"]):
                self.assertEqual(evaluate(r),r["expect"])
    def test_snapshot_not_asset(self):
        result=evaluate(cases()[0])
        self.assertEqual(result["candidate_match_groups"],1)
        self.assertIsNone(result["actual_distinct_assets"])
        self.assertIsNone(result["site_supply"])
