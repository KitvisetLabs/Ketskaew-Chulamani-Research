import json,unittest,hashlib
from pathlib import Path
from analyze_kc_buriram_shoulder_role_history import P,analyze
class TestScope(unittest.TestCase):
    def test_exact_reconciliation(self):
        d=json.loads(P.read_text(encoding="utf-8"))
        self.assertEqual(analyze(d),{"residuals":[0,0,0],"row_counts":[21,12,16],"planned_units":[23,12,21],"common_64_65":["BR3001","BR3061","BR4011"],"common_64_66":["BR3001","BR3052","BR4017","BR4056","BR4072","BR5053"],"common_65_66":["BR3001"],"br3001_planned_budget":[12000000,25000000,25000000],"br3001_planned_units":[1,1,2]})
    def test_prior_exact_fy66(self):
        d=json.loads(P.read_text(encoding="utf-8"));p=d["prior_fy66_fixture"]
        raw=(Path(__file__).resolve().parents[1]/p["path"]).read_bytes()
        self.assertEqual(hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\0"+raw).hexdigest(),p["git_blob"])
        prior=json.loads(raw)
        self.assertEqual(d["sources"][2]["rows"],[[r["road"].replace(".",""),r["quantity_place"],r["budget_thb"]] for r in prior["rows"]])
    def test_actual_unknown(self):
        d=json.loads(P.read_text(encoding="utf-8"))
        for k in ("actual_assets","actual_cost","actual_site_access","title","permissions","engineering","peace_efficacy"):self.assertIsNone(d[k])
        self.assertEqual((d["owner_site"]["lat"],d["owner_site"]["lon"]),(15.6882795,102.9898702))
