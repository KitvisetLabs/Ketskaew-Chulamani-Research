import unittest
from analyze_kc_rmut_condensate_concrete_endpoint_scope import cases,evaluate
class TestFixture(unittest.TestCase):
    def test_cases(self):
        for r in cases():
            with self.subTest(case=r["id"]):
                self.assertEqual(evaluate(r),r["expect"])
    def test_distinct_setting_intervals(self):
        r=evaluate(cases()[0]);self.assertEqual((r["initial_difference_min"],r["final_difference_min"],r["interval_difference_min"]),(-13,-8,5))
