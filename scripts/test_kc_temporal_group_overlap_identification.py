import json,unittest
from analyze_kc_temporal_group_overlap_identification import P,analyze
class TestScope(unittest.TestCase):
    def test_group_overlap(self):
        d=json.loads(P.read_text(encoding="utf-8"))
        self.assertEqual(analyze(d),{"global_pairwise_matches":720,"known_triple_matches":360,"known_triple_group_counts":{"0,1":180,"1,0":180},"specified_group_marginal_matches":72,"specified_group_marginal_joint_counts":{"0,0":36,"1,0":36},"actual":None})
    def test_actual_unknown(self):
        d=json.loads(P.read_text(encoding="utf-8"))
        for k in ("actual_site_route","actual_opening","actual_attendance","actual_demand","actual_rights","actual_permissions","peace_efficacy"):self.assertIsNone(d[k])
        self.assertEqual((d["owner_site"]["latitude"],d["owner_site"]["longitude"]),(15.6882795,102.9898702))
