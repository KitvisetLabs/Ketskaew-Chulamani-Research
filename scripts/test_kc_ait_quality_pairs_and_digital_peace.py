import unittest
from analyze_kc_ait_quality_pairs_and_digital_peace import cases,evaluate
class TestFixture(unittest.TestCase):
    def test_cases(self):
        for r in cases():
            with self.subTest(case=r["id"]):
                self.assertEqual(evaluate(r),r["expect"])
    def test_missing_cannot_substitute(self):
        self.assertIsNone(evaluate(cases()[2])["bod_pct"])
        self.assertIsNone(evaluate(cases()[0])["accepted_use"])
