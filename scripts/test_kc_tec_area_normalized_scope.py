import unittest
from analyze_kc_tec_area_normalized_scope import cases,evaluate
class TestFixture(unittest.TestCase):
    def test_cases(self):
        for r in cases():
            with self.subTest(case=r["id"]):
                self.assertEqual(evaluate(r),r["expect"])
    def test_reported_pair(self):
        self.assertAlmostEqual(19/16-1,.1875)
        self.assertAlmostEqual(95.1/64.1-1,.48361934,places=6)
        self.assertLess((19.5/95.1)/(15.5/64.1),.85)
        self.assertAlmostEqual((19/95.1)/(16/64.1),.8004,places=3)
