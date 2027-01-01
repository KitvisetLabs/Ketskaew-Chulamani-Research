import json,unittest
from pathlib import Path
from analyze_kc_temporal_same_path_distinct_document_bytes import P,analyze
class TestScope(unittest.TestCase):
    def test_exact_prefix(self):
        d=json.loads(P.read_text(encoding="utf-8"));raw=(Path(__file__).resolve().parents[1]/d["path"]).read_bytes();self.assertEqual(analyze(d,raw),d["expected"])
        self.assertFalse(analyze(d,b"X"+raw[1:])["new_blob_exact"])
    def test_actual_unknown(self):
        d=json.loads(P.read_text(encoding="utf-8"))
        for k in ("actual_site_route","actual_opening","actual_attendance","actual_demand","actual_rights","actual_permissions","peace_efficacy"):self.assertIsNone(d[k])
        self.assertEqual((d["owner_site"]["latitude"],d["owner_site"]["longitude"]),(15.6882795,102.9898702))
