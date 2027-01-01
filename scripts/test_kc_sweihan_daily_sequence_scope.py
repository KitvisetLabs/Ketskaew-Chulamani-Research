import unittest
from analyze_kc_sweihan_daily_sequence_scope import cases,evaluate
class TestFixture(unittest.TestCase):
    def test_cases(self):
        for r in cases():
            with self.subTest(case=r["id"]):
                self.assertEqual(evaluate(r),r["expect"])
    def test_balance_and_same_envelope(self):
        for r in cases():
            self.assertEqual((min(r["daily"]),max(r["daily"]),sum(r["daily"])),(50,120,320))
            actual=evaluate(r)
            self.assertEqual(r["opening"]+actual["gross"],320-actual["shortage"]+actual["closing"])
