import json,unittest
from analyze_kc_temporal_unequal_cost_exact_cap import P,analyze
class TestScope(unittest.TestCase):
    def test_budget_modes(self):
        d=json.loads(P.read_text(encoding="utf-8"));r=analyze(d)
        self.assertEqual(r["exact_feasible_budgets"],[8,10,11,13,14,16])
        self.assertEqual(r["exact_robust_budgets"],[8,10,11,13,14,16])
        self.assertEqual((r["cap_feasible_min"],r["cap_robust_budgets"],r["exact_empty_budgets"]),(8,[],[1,15]))
        self.assertEqual(r["selected_budget_results"]["9"],["0","0","1/2","0"])
        self.assertEqual(r["selected_budget_results"]["15"],[None,None,"3/4","0"])
    def test_actual_unknown(self):
        d=json.loads(P.read_text(encoding="utf-8"))
        for k in ("actual_site_route","actual_opening","actual_attendance","actual_demand","actual_rights","actual_permissions","peace_efficacy"):self.assertIsNone(d[k])
        self.assertEqual((d["owner_site"]["latitude"],d["owner_site"]["longitude"]),(15.6882795,102.9898702))
