import json,unittest
from analyze_kc_temporal_attainable_fairness_vectors import P,analyze
class TestScope(unittest.TestCase):
    def test_vectors(self):
        d=json.loads(P.read_text(encoding="utf-8"))
        self.assertEqual(analyze(d),{"matching_global":360,"attainable_vectors":{"0,1/4":240,"1/2,0":120},"individual_upper":["1/2","1/4"],"simultaneous_upper_attainable":False,"minimum_group_rates":["0"],"equal_group_rates":["1/8","1/4"],"pooled":"1/6","actual":None})
    def test_actual_unknown(self):
        d=json.loads(P.read_text(encoding="utf-8"))
        for k in ("actual_site_route","actual_opening","actual_attendance","actual_demand","actual_rights","actual_permissions","peace_efficacy"):self.assertIsNone(d[k])
        self.assertEqual((d["owner_site"]["latitude"],d["owner_site"]["longitude"]),(15.6882795,102.9898702))
