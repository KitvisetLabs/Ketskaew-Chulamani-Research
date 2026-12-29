import unittest
from analyze_kc_awg_inventory_comparison_gate import cases,evaluate,historical_markers

class ReviewTests(unittest.TestCase):
    def test_cases(self):
        for row in cases():
            with self.subTest(row=row["id"]):
                self.assertEqual(evaluate(row),row["expect"])
    def test_prior_records(self):
        self.assertEqual(historical_markers(),(8,49))
