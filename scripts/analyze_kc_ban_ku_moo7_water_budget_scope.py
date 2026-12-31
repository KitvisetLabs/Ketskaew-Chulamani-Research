import json
from pathlib import Path
from fractions import Fraction

def load():
    p=Path(__file__).resolve().parents[1]/"02-Design-and-Architecture/pre_feasibility/kc_ban_ku_moo7_water_budget_scope_fixture.json"
    return json.loads(p.read_text(encoding="utf-8"))

def analyze(data):
    a,b=data["source"]["rows"]
    return {"placements":len(a["budget_thb"])+len(b["budget_thb"]),
            "water_row_sum":sum(a["budget_thb"]),
            "bridge_row_sum":sum(b["budget_thb"]),
            "single_year_total":a["budget_thb"][0]+b["budget_thb"][0],
            "all_placement_total":sum(a["budget_thb"])+sum(b["budget_thb"]),
            "water_share":Fraction(sum(a["budget_thb"]),sum(a["budget_thb"])+sum(b["budget_thb"])),
            "actual_spend":None,"actual_sites":None}

if __name__=="__main__":
    print(analyze(load()))
