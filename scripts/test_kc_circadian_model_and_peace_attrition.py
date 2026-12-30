import unittest
from analyze_kc_circadian_model_and_peace_attrition import cases,evaluate
class TestFixture(unittest.TestCase):
    def test_cases(self):
        for r in cases():
            with self.subTest(case=r["id"]):
                self.assertEqual(evaluate(r),r["expect"])
    def test_selected_sample_not_causal(self):
        self.assertIsNone(evaluate(cases()[0])["causal_estimate"])
        self.assertIsNone(evaluate(cases()[0])["actual_energy"])
