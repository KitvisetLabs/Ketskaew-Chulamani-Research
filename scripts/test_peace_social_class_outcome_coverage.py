import unittest
from analyze_peace_social_class_outcome_coverage import cases,evaluate
class TestFixture(unittest.TestCase):
    def test_cases(self):
        for r in cases():
            with self.subTest(case=r["id"]):
                self.assertEqual(evaluate(r),r["expect"])
    def test_coverage(self):
        r=cases()[-1].copy();r["other"]=None
        self.assertEqual(evaluate(r),{"state":"hold","efficacy":False})
