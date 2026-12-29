import unittest
from analyze_kc_ait_outlet_and_peace_acknowledgment import cases,evaluate
class TestFixture(unittest.TestCase):
    def test_cases(self):
        for r in cases():
            with self.subTest(case=r["id"]):
                self.assertEqual(evaluate(r),r["expect"])
    def test_denominator_conflict(self):
        self.assertIsNone(evaluate(cases()[1])["inlet_pct"])
        self.assertIsNone(evaluate(cases()[0])["accepted_reuse"])
