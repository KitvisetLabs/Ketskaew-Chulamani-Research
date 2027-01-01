import json,unittest
from analyze_kc_temporal_hypothetical_budget_maxmin import P,analyze
class TestScope(unittest.TestCase):
    def test_budget(self):
        d=json.loads(P.read_text(encoding="utf-8"));r=analyze(d)
        self.assertEqual(r,{"budgets":[0,1,2,3,4,5,6],"allocation_counts":[1,2,3,3,3,2,1],"best_min_group":["0","0","1/4","1/2","1/2","3/4","1"],"worst_min_group":["0","0","0","0","0","1/2","1"],"threshold_feasible":[False,False,False,True,True,True,True],"threshold_robust":[False,False,False,False,False,True,True],"minimum_budget_feasible":3,"minimum_budget_robust":5,"actual":None})
    def test_actual_unknown(self):
        d=json.loads(P.read_text(encoding="utf-8"))
        for k in ("actual_site_route","actual_opening","actual_attendance","actual_demand","actual_rights","actual_permissions","peace_efficacy"):self.assertIsNone(d[k])
        self.assertEqual((d["owner_site"]["latitude"],d["owner_site"]["longitude"]),(15.6882795,102.9898702))
