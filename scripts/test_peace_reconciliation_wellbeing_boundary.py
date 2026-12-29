import unittest
from analyze_peace_reconciliation_wellbeing_boundary import cases,evaluate
class TestFixture(unittest.TestCase):
    def test_cases(self):
        for r in cases():
            with self.subTest(case=r["id"]):
                self.assertEqual(evaluate(r),r["expect"])
    def test_harm_noncompensatory(self):
        r=cases()[-1].copy();r["health"]=False
        self.assertEqual(evaluate(r),{"state":"stop","efficacy":False})
