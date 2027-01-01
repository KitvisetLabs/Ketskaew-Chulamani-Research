import json,unittest
from analyze_kc_temporal_candidate_metadata_conflict import P,analyze
class TestScope(unittest.TestCase):
    def test_conflicting_candidates(self):
        d=json.loads(P.read_text(encoding="utf-8"));self.assertEqual(analyze(d),d["expected"])
    def test_actual_unknown(self):
        d=json.loads(P.read_text(encoding="utf-8"))
        for k in ("actual_site_route","actual_opening","actual_attendance","actual_demand","actual_rights","actual_permissions","peace_efficacy"):self.assertIsNone(d[k])
        self.assertEqual((d["owner_site"]["latitude"],d["owner_site"]["longitude"]),(15.6882795,102.9898702))
