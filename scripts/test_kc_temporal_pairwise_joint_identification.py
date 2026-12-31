import json,unittest
from analyze_kc_temporal_pairwise_joint_identification import P,analyze
class TestScope(unittest.TestCase):
    def test_pairwise(self):
        d=json.loads(P.read_text(encoding="utf-8"))
        self.assertEqual(analyze(d),{"combinations":4500,"matching_pairwise":720,"triple_distribution":{"0":360,"1":360},"triple_bounds":[0,1],"example_triples":[0,1],"actual_joint":None})
    def test_actual_unknown(self):
        d=json.loads(P.read_text(encoding="utf-8"))
        for k in ("actual_site_route","actual_opening","actual_attendance","actual_demand","actual_rights","actual_permissions","peace_efficacy"):self.assertIsNone(d[k])
        self.assertEqual((d["owner_site"]["latitude"],d["owner_site"]["longitude"]),(15.6882795,102.9898702))
