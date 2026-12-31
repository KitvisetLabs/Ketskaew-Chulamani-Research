import json
from fractions import Fraction
from pathlib import Path

def load():
    p=Path(__file__).resolve().parents[1]/"02-Design-and-Architecture/pre_feasibility/kc_ban_du_road_budget_stage_scope_fixture.json"
    return json.loads(p.read_text(encoding="utf-8"))

def analyze(data):
    a,b=data["source"]["rows"]
    area=a["width_m"]*a["length_m"]
    return {"nominal_area":area,"area_matches_printed":area==a["reported_area_m2"],
            "budget_per_reported_area":[Fraction(r["budget_thb"],r["reported_area_m2"]) for r in (a,b)],
            "nominal_layer_volume":area*Fraction(str(a["thickness_m"])),
            "actual_completion":None,"actual_site_access":None}

if __name__=="__main__":
    print(analyze(load()))
