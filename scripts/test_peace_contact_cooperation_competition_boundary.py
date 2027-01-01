import unittest
from analyze_peace_contact_cooperation_competition_boundary import cases,evaluate
class TestFixture(unittest.TestCase):
    def test_cases(self):
        for r in cases():
            with self.subTest(case=r["id"]):
                self.assertEqual(evaluate(r),r["expect"])
    def test_missing_adverse(self):
        r=cases()[-1].copy();r["adverse_checked"]=None
        self.assertEqual(evaluate(r),{"state":"hold","efficacy":False})
