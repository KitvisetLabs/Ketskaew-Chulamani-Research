import unittest
from analyze_kc_rmut_companion_concrete_age_scope import cases,evaluate
class TestFixture(unittest.TestCase):
    def test_cases(self):
        for r in cases():
            with self.subTest(case=r["id"]):
                self.assertEqual(evaluate(r),r["expect"])
    def test_age_not_constant(self):
        self.assertNotEqual(evaluate(cases()[0])["same_age_percent"],evaluate(cases()[1])["same_age_percent"])
