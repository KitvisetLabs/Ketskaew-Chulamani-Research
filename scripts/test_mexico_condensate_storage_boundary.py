import unittest
from analyze_mexico_condensate_storage_boundary import cases,evaluate,actual_turnover

class ReviewTests(unittest.TestCase):
    def test_cases(self):
        for row in cases():
            with self.subTest(row=row["id"]):
                self.assertEqual(evaluate(row),row["expect"])
    def test_unknown_actual(self):
        self.assertIsNone(actual_turnover(None,None,None))
        self.assertEqual(actual_turnover(1,2,3),"qualified_hydraulic_model_required")
