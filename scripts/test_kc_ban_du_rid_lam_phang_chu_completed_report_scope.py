import unittest
from analyze_kc_ban_du_rid_lam_phang_chu_completed_report_scope import cases,evaluate
class TestFixture(unittest.TestCase):
    def test_cases(self):
        for r in cases():
            with self.subTest(case=r["id"]):
                self.assertEqual(evaluate(r),r["expect"])
    def test_completion_distinct_budget(self):
        rows=cases()
        self.assertEqual(evaluate(rows[0])["disbursement_pct"],evaluate(rows[2])["disbursement_pct"])
        self.assertNotEqual(evaluate(rows[0])["reported_complete"],evaluate(rows[2])["reported_complete"])
        self.assertIsNone(evaluate(rows[0])["owner_site_supply"])
