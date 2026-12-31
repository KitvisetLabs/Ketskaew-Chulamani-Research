import json,unittest
from analyze_kc_temporal_group_pair_overlap_bounds import P,analyze
class TestScope(unittest.TestCase):
    def test_bounds(self):
        d=json.loads(P.read_text(encoding="utf-8"));r=analyze(d)
        self.assertEqual(r,{"global_count":720,"group1_route_opening":{"0":{"0,0":72,"0,1":72},"1":{"0,0":216,"0,1":108,"1,0":108},"2":{"0,0":72,"1,0":72}},"group1_pair1_joint_bounds":[[0,1],[0,1]],"actual":None})
    def test_actual_unknown(self):
        d=json.loads(P.read_text(encoding="utf-8"))
        for k in ("actual_site_route","actual_opening","actual_attendance","actual_demand","actual_rights","actual_permissions","peace_efficacy"):self.assertIsNone(d[k])
        self.assertEqual((d["owner_site"]["latitude"],d["owner_site"]["longitude"]),(15.6882795,102.9898702))
