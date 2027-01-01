import unittest
from analyze_yangsi_rice_data_reconciliation import cases,evaluate,na_phu_yield

class ReviewTests(unittest.TestCase):
    def test_cases(self):
        for row in cases():
            with self.subTest(row=row["id"]):
                self.assertEqual(evaluate(row),row["expect"])
    def test_yield(self):
        self.assertEqual(na_phu_yield(),("0.04156293",True))
