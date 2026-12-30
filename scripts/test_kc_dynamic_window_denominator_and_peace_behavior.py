import unittest
from analyze_kc_dynamic_window_denominator_and_peace_behavior import cases,evaluate
class TestFixture(unittest.TestCase):
    def test_cases(self):
        for r in cases():
            with self.subTest(case=r["id"]):
                self.assertEqual(evaluate(r),r["expect"])
    def test_distinct_scope(self):
        self.assertIsNone(evaluate(cases()[0])["actual_energy"])
        self.assertIsNone(evaluate(cases()[0])["peace"])
