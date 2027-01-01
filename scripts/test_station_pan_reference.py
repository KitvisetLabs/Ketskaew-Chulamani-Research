import json
import unittest
from analyze_station_pan_reference import FIXTURE,depth_difference
class TestStationPan(unittest.TestCase):
    def test_source_comparisons(self):
        d=json.loads(FIXTURE.read_text()); self.assertEqual(d["station_id"],48382); self.assertTrue(all(v is None for v in d["actual"].values()))
        for c in d["comparisons"]:
            with self.subTest(period=c["period"]): self.assertAlmostEqual(depth_difference(c["rain_mm"],c["pan_mm"]),c["expected_difference_mm"])
    def test_missing(self):
        self.assertIsNone(depth_difference(100,None)); self.assertIsNone(depth_difference(None,100))
    def test_invalid(self):
        with self.assertRaises(ValueError): depth_difference(1,-1)
