import unittest
from analyze_kc_na_pho_road_plan_replication_scope import analyze,load

class TestRoadPlans(unittest.TestCase):
    def test_scope(self):
        d=load()
        a=analyze(d)
        self.assertEqual(a["document_sums"],[142,142,142])
        self.assertEqual(a["distinct_document_vectors"],1)
        self.assertEqual(a["na_pho_mentions"],3)
        self.assertEqual(a["naive_na_pho_sum"],75)
        self.assertEqual(a["distinct_na_pho_distance_values"],[25])
        self.assertIsNone(a["actual_geometry"])
        self.assertIsNone(a["actual_site_access"])
        for k in ("actual_route_geometry","actual_access","site_rights","site_permits","peace_efficacy"):
            self.assertIsNone(d[k])
