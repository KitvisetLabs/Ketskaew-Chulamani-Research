import unittest
from analyze_kc_daylight_grid_and_partner_trust import cases,evaluate
class TestFixture(unittest.TestCase):
    def test_cases(self):
        for r in cases():
            with self.subTest(case=r["id"]):
                self.assertEqual(evaluate(r),r["expect"])
    def test_modeled_not_glare(self):
        self.assertIsNone(evaluate(cases()[0])["actual_glare"])
        self.assertIsNone(evaluate(cases()[0])["peace"])
