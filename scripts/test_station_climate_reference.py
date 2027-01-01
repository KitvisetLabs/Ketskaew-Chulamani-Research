import json
import unittest
from analyze_station_climate_reference import FIXTURE,share
class TestStationClimate(unittest.TestCase):
    def test_source_arithmetic(self):
        d=json.loads(FIXTURE.read_text()); s=d["station"]; m=s["monthly_mean_rain_mm"]; self.assertEqual(s["id"],48382); self.assertTrue(all(v is None for v in d["actual"].values())); self.assertIsNone(s["sunshine_hours"])
        self.assertAlmostEqual(m["Aug"]+m["Sep"],d["derived"]["aug_sep_total_mm"]); self.assertAlmostEqual(share([m["Aug"],m["Sep"]],s["annual_mean_rain_mm"]),d["derived"]["aug_sep_share_of_annual_mean"]); self.assertEqual(m["Dec"]+m["Jan"],10)
    def test_missing_not_zero(self):
        self.assertIsNone(share([None,4],100)); self.assertIsNone(share([2,4],None))
    def test_outside_context(self):
        for m,a in [([2,4],0),([200],100),([-1],100)]:
            with self.subTest(m=m,a=a),self.assertRaises(ValueError): share(m,a)
