import unittest
from analyze_na_phu_plan_stage_trace import cases,evaluate,intervals

class ReviewTests(unittest.TestCase):
    def test_cases(self):
        for row in cases():
            with self.subTest(row=row["id"]):
                self.assertEqual(evaluate(row),row["expect"])
    def test_reported_time_intervals(self):
        self.assertEqual(intervals(cases()),[264.0,4.0])
