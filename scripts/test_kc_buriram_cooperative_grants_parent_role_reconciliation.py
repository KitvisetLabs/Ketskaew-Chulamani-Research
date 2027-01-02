import json, unittest
from pathlib import Path
from analyze_kc_buriram_cooperative_grants_parent_role_reconciliation import result
class HistoricalScope(unittest.TestCase):
    def test_scope(self):
        f=json.loads((Path(__file__).resolve().parents[1]/"02-Design-and-Architecture/pre_feasibility/kc_buriram_cooperative_grants_parent_role_reconciliation_fixture.json").read_text())
        self.assertEqual(result(),f["expected"])
        self.assertEqual((f["owner_site"]["wgs84_lat"],f["owner_site"]["wgs84_lon"]),(15.6882795,102.9898702))
        for k in ("actual_assets","actual_access","actual_rights","actual_delivery","actual_works","actual_cost","actual_permits","peace_efficacy","actual_city_forecast","actual_population","actual_capacity","actual_currency_expenditures","actual_service"): self.assertIsNone(f[k])
