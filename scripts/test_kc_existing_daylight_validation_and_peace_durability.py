import unittest
from analyze_kc_existing_daylight_validation_and_peace_durability import cases,evaluate
class TestFixture(unittest.TestCase):
    def test_cases(self):
        for r in cases():
            with self.subTest(case=r["id"]):
                self.assertEqual(evaluate(r),r["expect"])
    def test_error_not_savings(self):
        self.assertIsNone(evaluate(cases()[0])["actual_savings"])
        self.assertIsNone(evaluate(cases()[0])["peace"])
