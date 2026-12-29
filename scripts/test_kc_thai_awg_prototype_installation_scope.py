import unittest
from analyze_kc_thai_awg_prototype_installation_scope import cases,evaluate
class TestFixture(unittest.TestCase):
    def test_cases(self):
        for r in cases():
            with self.subTest(case=r["id"]):
                self.assertEqual(evaluate(r),r["expect"])
    def test_reported_quantity_ratio(self):
        self.assertAlmostEqual(119.2/20000*100,0.596)
