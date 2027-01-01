import unittest
from analyze_kc_pattani_condensate_competing_use import cases,evaluate
class TestFixture(unittest.TestCase):
    def test_cases(self):
        for r in cases():
            with self.subTest(case=r["id"]):
                self.assertEqual(evaluate(r),r["expect"])
    def test_no_double_count(self):
        self.assertEqual(evaluate(cases()[0])["conditional_irrigation_l"],0)
