import json
from pathlib import Path
from fractions import Fraction

def load():
    p=Path(__file__).resolve().parents[1]/"02-Design-and-Architecture/pre_feasibility/kc_na_pho_drr_road_budget_roles_fixture.json"
    return json.loads(p.read_text(encoding="utf-8"))

def analyze(data):
    rows=data["source"]["rows"]
    a=[r for r in rows if r["road"]=="BR.5045"]
    b=[r for r in rows if r["road"]=="BR.5024"]
    return {"document_rows":len(rows),"distinct_road_labels":len({r["road"] for r in rows}),
            "budget_5045":sum(r["budget_thb"] for r in a),"budget_5024":sum(r["budget_thb"] for r in b),
            "selected_budget_sum":sum(r["budget_thb"] for r in rows),
            "safety_share_5045":Fraction(a[1]["budget_thb"],sum(r["budget_thb"] for r in a)),
            "actual_spend":None,"actual_site_access":None}

if __name__=="__main__":
    print(analyze(load()))
