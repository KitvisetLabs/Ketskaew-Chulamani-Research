import unittest
from analyze_kc_fog_generated_reaching_accepted_scope import cases,evaluate
class TestFixture(unittest.TestCase):
    def test_cases(self):
        for r in cases():
            with self.subTest(case=r["id"]):
                self.assertEqual(evaluate(r),r["expect"])
    def test_reaching_range(self):
        ratios=[evaluate({"generated":400,"reaches":j,"collected":40,"accepted":None})[1] for j in range(40,401)]
        self.assertEqual((min(ratios),max(ratios),len(ratios)),(.1,1,361))
