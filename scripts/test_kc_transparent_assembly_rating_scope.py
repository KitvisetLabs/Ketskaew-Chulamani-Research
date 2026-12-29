import unittest
from analyze_kc_transparent_assembly_rating_scope import cases,evaluate
class TestFixture(unittest.TestCase):
    def test_cases(self):
        for r in cases():
            with self.subTest(case=r["id"]):
                self.assertEqual(evaluate(r),r["expect"])
    def test_glass_only(self):
        r=cases()[1].copy(); r["whole"]=False
        self.assertEqual(evaluate(r),{"state":"hold","design_approved":False})
