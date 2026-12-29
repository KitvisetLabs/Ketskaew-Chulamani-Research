import json
import unittest
from analyze_na_phu_boundary_review import FIXTURE,difference
class TestBoundaryDiscrepancy(unittest.TestCase):
    def test_arithmetic(self):
        d=json.loads(FIXTURE.read_text()); a=d["reported"]; v=d["derived"]; self.assertTrue(all(x is None for x in d["actual"].values())); self.assertAlmostEqual(a["ldd_area_rai"]/a["rai_per_km2"],v["ldd_area_km2"]); x=difference(a["sao_area_km2"],a["ldd_area_rai"],a["rai_per_km2"]); self.assertAlmostEqual(x,v["absolute_area_difference_km2"]); self.assertAlmostEqual(x/a["sao_area_km2"],v["relative_difference_against_sao"])
    def test_unknown_not_zero(self): self.assertIsNone(difference(None,18118,625))
    def test_invalid_factor(self):
        with self.assertRaises(ValueError): difference(34,18118,0)
