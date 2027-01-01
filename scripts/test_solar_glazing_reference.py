import json
import unittest
from analyze_solar_glazing_reference import FIXTURE,admitted
class TestSolarReference(unittest.TestCase):
    def test_scenarios(self):
        d=json.loads(FIXTURE.read_text())
        self.assertTrue(all(v is None for v in d["actual"].values()))
        for c in d["scenarios"]:
            with self.subTest(case=c["id"]):
                result=admitted(c["g"],c["incident_w"])
                if c["expected"] is None:
                    self.assertIsNone(result)
                else:
                    self.assertAlmostEqual(result,c["expected"])
    def test_fraction_bounds(self):
        for g,p in [(1.1,100),(-.1,100),(.5,-1),(True,100),(.5,float("inf"))]:
            with self.subTest(g=g,p=p),self.assertRaises(ValueError):
                admitted(g,p)
    def test_equal_incident_counterexample(self):
        self.assertLess(admitted(.27,2000),admitted(.42,2000))
        self.assertGreater(admitted(.27,2000),admitted(.42,1000))
