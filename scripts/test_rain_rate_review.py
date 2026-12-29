import json
import unittest
from analyze_rain_rate_review import FIXTURE,aggregate
class TestRainRates(unittest.TestCase):
    def test_cases(self):
        d=json.loads(FIXTURE.read_text())
        self.assertTrue(all(v is None for v in d["actual"].values()))
        for c in d["cases"]:
            with self.subTest(case=c["id"]):
                self.assertEqual(aggregate(c["rates"],c["unit"]),c["expected"])
    def test_equal_depth_different_peak(self):
        a,b=aggregate([20,0,10,0],"mm/h"),aggregate([7.5]*4,"mm/h")
        self.assertEqual(a[0],b[0]); self.assertNotEqual(a[1],b[1])
    def test_invalid(self):
        for rates in ([1,2,3,-1],[1,2,3,float("nan")],[True,1,2,3]):
            with self.subTest(rates=rates),self.assertRaises(ValueError):
                aggregate(rates,"mm/h")
