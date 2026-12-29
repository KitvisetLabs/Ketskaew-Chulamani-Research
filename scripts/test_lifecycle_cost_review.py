import json
import unittest
from analyze_lifecycle_cost_review import FIXTURE,present_value

class TestLifecycleCost(unittest.TestCase):
    def test_cases(self):
        d=json.loads(FIXTURE.read_text())
        self.assertTrue(all(v is None for v in d["actual"].values()))
        for s in d["scenarios"]:
            with self.subTest(id=s["id"]):
                result=present_value(s["cash"],s["rate"],s["comparable_service"])
                if s["expected"] is None:
                    self.assertIsNone(result)
                else:
                    self.assertAlmostEqual(result,s["expected"])
    def test_negative_rate_and_bool(self):
        for cash,rate in [([1,2],-1),([True],0),([1],True),([1,float("inf")],0)]:
            with self.subTest(cash=cash,rate=rate),self.assertRaises(ValueError):
                present_value(cash,rate,True)
    def test_missing_is_not_zero(self):
        self.assertIsNone(present_value([100,None],0,True))
