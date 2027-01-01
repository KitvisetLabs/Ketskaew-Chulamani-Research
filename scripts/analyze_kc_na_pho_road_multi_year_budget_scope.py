import json
from fractions import Fraction
from pathlib import Path

def load():
    p=Path(__file__).resolve().parents[1]/"02-Design-and-Architecture/pre_feasibility/kc_na_pho_road_multi_year_budget_scope_fixture.json"
    return json.loads(p.read_text(encoding="utf-8"))

def analyze(data):
    a,b,c=data["sources"]
    return {"selected_budget_sum":sum(r["budget_thb"] for r in data["sources"]),
            "5045_budget_sum":a["budget_thb"]+b["budget_thb"],
            "hazard_budget_per_declared_place":Fraction(c["budget_thb"],c["count"]),
            "certificate_candidate_count":len(data["indexed_certificate_candidates"]["records"]),
            "actual_spend":None,"actual_completion":None,"actual_site_access":None}

if __name__=="__main__":
    print(analyze(load()))
