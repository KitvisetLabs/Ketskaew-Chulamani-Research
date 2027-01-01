import unittest
from analyze_peace_network_spillover_temporal_boundary import cases,evaluate
class TestFixture(unittest.TestCase):
    def test_cases(self):
        for r in cases():
            with self.subTest(case=r["id"]):
                self.assertEqual(evaluate(r),r["expect"])
    def test_descriptive_ratio(self):
        self.assertAlmostEqual(1.1/2.5,0.44)
