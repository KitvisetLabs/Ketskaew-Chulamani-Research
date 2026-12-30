import unittest
from analyze_kc_lighting_end_use_and_peace_donation_scope import cases,evaluate
class TestFixture(unittest.TestCase):
    def test_cases(self):
        for r in cases():
            with self.subTest(case=r["id"]):
                self.assertEqual(evaluate(r),r["expect"])
    def test_null_share_blocks_extrapolation(self):
        self.assertIsNone(evaluate(cases()[1])["conditional_high_pct"])
        self.assertIsNone(evaluate(cases()[0])["causal_peace"])
