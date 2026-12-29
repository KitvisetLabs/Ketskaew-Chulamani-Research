import unittest
from analyze_peace_empathy_contact_spillover_scope import cases,evaluate
class TestFixture(unittest.TestCase):
    def test_cases(self):
        for r in cases():
            with self.subTest(case=r["id"]):
                self.assertEqual(evaluate(r),r["expect"])
    def test_no_spillover_no_global_claim(self):
        r=cases()[-1].copy();r["spillover"]=False
        self.assertEqual(evaluate(r),{"state":"hold","efficacy":False})
