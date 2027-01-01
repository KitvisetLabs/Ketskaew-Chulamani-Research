import unittest
from analyze_peace_contact_active_comparator_boundary import cases,evaluate
class TestFixture(unittest.TestCase):
    def test_cases(self):
        for r in cases():
            with self.subTest(case=r["id"]):
                self.assertEqual(evaluate(r),r["expect"])
    def test_positive_contrast_insufficient(self):
        r=cases()[-1].copy(); r["baseline"]=False
        self.assertEqual(evaluate(r),{"state":"hold","efficacy":False})
