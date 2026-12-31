import json,unittest
from analyze_kc_buriram_lighting_role_history import P,analyze
class TestScope(unittest.TestCase):
    def test_lighting_scope(self):
        d=json.loads(P.read_text(encoding="utf-8"))
        self.assertEqual(analyze(d),{"lighting_residuals":[0,0],"lighting_planned_units":[11,2],"lighting_rows":[10,2],"shared_lighting_codes":["BR3009"],"shared_code_unit_rates":["3400000","1900000"],"br5024_distinct_roles_64":2})
    def test_actual_unknown(self):
        d=json.loads(P.read_text(encoding="utf-8"))
        for k in ("actual_assets","actual_cost","actual_site_access","title","permissions","engineering","peace_efficacy"):self.assertIsNone(d[k])
        self.assertEqual((d["owner_site"]["lat"],d["owner_site"]["lon"]),(15.6882795,102.9898702))
