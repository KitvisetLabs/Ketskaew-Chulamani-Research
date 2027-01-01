import json,unittest
from analyze_kc_temporal_joint_overlap_bounds import P,analyze
class TestScope(unittest.TestCase):
    def test_joint_bounds(self):
        d=json.loads(P.read_text(encoding="utf-8"))
        self.assertEqual(analyze(d),{"route_opening_bounds":[1,3],"triple_bounds":[0,2],"joint_combinations":4500,"counts_possible":[0,1,2],"independence_fraction":"1/9","independence_expected_count":"2/3","example_joint":[0,2],"accepted_actual":None})
    def test_actual_unknown(self):
        d=json.loads(P.read_text(encoding="utf-8"))
        for k in ("actual_site_route","actual_opening","actual_attendance","actual_demand","actual_rights","actual_permissions","peace_efficacy"):self.assertIsNone(d[k])
        self.assertEqual((d["owner_site"]["latitude"],d["owner_site"]["longitude"]),(15.6882795,102.9898702))
