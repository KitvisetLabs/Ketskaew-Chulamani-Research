import json
import unittest
from analyze_na_phu_resource_review import FIXTURE,trend_comparison_status
class TestNaPhuResource(unittest.TestCase):
    def test_reported_facts(self):
        d=json.loads(FIXTURE.read_text()); a=d["ldd"]; b=d["tmd"]; v=d["derived"]; self.assertTrue(all(x is None for x in d["actual"].values())); self.assertFalse(a["source_gis_areas_legal_use"]); self.assertEqual(a["public_borehole_records"]+a["private_borehole_records"],8); self.assertEqual(a["lowland_mapped_soil_units"]+a["upland_mapped_soil_units"],14); self.assertAlmostEqual(a["annual_mean_rain_mm"]-b["annual_mean_rain_mm"],v["regional_minus_station_normals_mm"]); self.assertEqual(trend_comparison_status(a,b),"hold_different_or_missing_period_scope")
    def test_matching_labels_not_trend(self):
        a={"period":"p","site_scope":"s"}; self.assertEqual(trend_comparison_status(a,a),"matching_labels_not_temporal_trend")
    def test_missing(self): self.assertEqual(trend_comparison_status({},{}),"hold_different_or_missing_period_scope")
