import unittest
from analyze_peace_mediation_ongoing_consent_scope import cases,evaluate
class TestFixture(unittest.TestCase):
    def test_cases(self):
        for r in cases():
            with self.subTest(case=r["id"]):
                self.assertEqual(evaluate(r),r["expect"])
    def test_withdrawal(self):
        r=cases()[0].copy();r["current"]=False
        self.assertEqual(evaluate(r),{"state":"stop","efficacy":False})
