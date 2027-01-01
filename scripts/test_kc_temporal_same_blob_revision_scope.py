import json,unittest
from pathlib import Path
from analyze_kc_temporal_same_blob_revision_scope import P,analyze
class TestScope(unittest.TestCase):
    def test_revision(self):
        d=json.loads(P.read_text(encoding="utf-8"));raw=(Path(__file__).resolve().parents[1]/d["expected_manifest"]["path"]).read_bytes();self.assertEqual(analyze(d,raw),d["expected"])
    def test_actual_unknown(self):
        d=json.loads(P.read_text(encoding="utf-8"))
        for k in ("actual_site_route","actual_opening","actual_attendance","actual_demand","actual_rights","actual_permissions","peace_efficacy"):self.assertIsNone(d[k])
        self.assertEqual((d["owner_site"]["latitude"],d["owner_site"]["longitude"]),(15.6882795,102.9898702))
