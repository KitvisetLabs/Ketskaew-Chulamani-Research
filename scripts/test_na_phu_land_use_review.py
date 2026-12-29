import json
import unittest
from analyze_na_phu_land_use_review import FIXTURE,ratio
class TestNaPhuLandUse(unittest.TestCase):
    def test_source_values(self):
        d=json.loads(FIXTURE.read_text()); a=d["area"]; v=d["derived"]; self.assertTrue(all(x is None for x in d["actual"].values())); self.assertEqual(a["natural_water_rai"]+a["built_water_rai"],a["water_rai"]); self.assertAlmostEqual(ratio(a["water_rai"],a["total_rai"]),v["water_percent"]); self.assertAlmostEqual(round(v["water_percent"],2),a["source_water_percent"]); self.assertAlmostEqual(round(v["community_percent"],2),a["source_community_percent"])
    def test_unknown_parcel(self): self.assertIsNone(ratio(None,18118))
    def test_invalid_boundary(self):
        with self.assertRaises(ValueError): ratio(20000,18118)
