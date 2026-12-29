import json
import unittest
from analyze_local_plan_target_review import FIXTURE,plan_rect_volume
class TestLocalPlanTargets(unittest.TestCase):
    def test_document_arithmetic(self):
        d=json.loads(FIXTURE.read_text()); self.assertTrue(all(x is None for x in d["actual"].values())); p=d["reported"]["nong_yai_plan"]; self.assertEqual(plan_rect_volume(p["width_m"],p["length_m"],p["average_depth_m"]),p["reported_excavated_material_m3"]); self.assertEqual(p["reported_excavated_material_m3"],200000); self.assertIsNone(d["actual"]["storage_water_volume"])
    def test_missing_and_bad(self):
        self.assertIsNone(plan_rect_volume(200,500,None))
        with self.assertRaises(ValueError): plan_rect_volume(200,-500,2)
