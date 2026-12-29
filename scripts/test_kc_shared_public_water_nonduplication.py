import unittest
from analyze_kc_shared_public_water_nonduplication import cases,evaluate
class TestFixture(unittest.TestCase):
    def test_cases(self):
        for r in cases():
            with self.subTest(case=r["id"]):
                self.assertEqual(evaluate(r),r["expect"])
    def test_all_partition(self):
        v=[evaluate({"x":x,"y":60-x,"eligible":True})["unmet_l"] for x in range(61)]
        self.assertEqual((min(v),max(v)),(10,35))
