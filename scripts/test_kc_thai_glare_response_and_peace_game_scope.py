import unittest
from analyze_kc_thai_glare_response_and_peace_game_scope import cases,evaluate
class TestFixture(unittest.TestCase):
    def test_cases(self):
        for r in cases():
            with self.subTest(case=r["id"]):
                self.assertEqual(evaluate(r),r["expect"])
    def test_no_population_inference(self):
        self.assertIsNone(evaluate(cases()[0])["actual_glare"])
        self.assertIsNone(evaluate(cases()[0])["causal_peace"])
