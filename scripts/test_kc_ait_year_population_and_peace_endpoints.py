import unittest
from analyze_kc_ait_year_population_and_peace_endpoints import cases,evaluate
class TestFixture(unittest.TestCase):
    def test_cases(self):
        for r in cases():
            with self.subTest(case=r["id"]):
                self.assertEqual(evaluate(r),r["expect"])
    def test_mismatched_no_per_capita(self):
        self.assertIsNone(evaluate(cases()[1])["conditional_per_capita"])
