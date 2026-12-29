import unittest
from analyze_peace_community_behavioral_spillover_scope import cases,evaluate
class TestFixture(unittest.TestCase):
    def test_cases(self):
        for r in cases():
            with self.subTest(case=r["id"]):
                self.assertEqual(evaluate(r),r["expect"])
    def test_perception_not_behavior(self):
        r=cases()[-1].copy();r["behavior"]=None
        self.assertEqual(evaluate(r),{"state":"hold","efficacy":False})
