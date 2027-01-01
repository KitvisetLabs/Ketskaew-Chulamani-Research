import unittest
from analyze_peace_school_safety_outcome_temporal_scope import cases,evaluate
class TestFixture(unittest.TestCase):
    def test_cases(self):
        for r in cases():
            with self.subTest(case=r["id"]):
                self.assertEqual(evaluate(r),r["expect"])
    def test_followup(self):
        r=cases()[-1].copy();r["followup"]=None
        self.assertEqual(evaluate(r),{"state":"hold","efficacy":False})
