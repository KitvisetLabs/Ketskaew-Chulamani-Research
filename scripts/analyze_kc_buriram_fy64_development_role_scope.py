import json
from fractions import Fraction
from pathlib import Path
P=Path(__file__).resolve().parents[1]/"02-Design-and-Architecture/pre_feasibility/kc_buriram_fy64_development_role_scope_fixture.json"
def analyze(d):
    s=d["source"]; old=d["prior"]["road_rows"]
    return dict(residuals=[s["parent"]-s["road_standard"]-s["bridge"]-s["support"],s["road_standard"]-sum(x["budget"] for x in s["road_rows"]),s["bridge"]-sum(x["budget"] for x in s["bridge_rows"]),s["support"]-s["support_building"]-s["support_renovation"]],road_km=str(sum(Fraction(x["km"]) for x in s["road_rows"])),bridge_m=sum(x["m"] for x in s["bridge_rows"]),row_budget_ratios=[str(Fraction(a["budget"],b["budget"])) for a,b in zip(s["road_rows"],old)],same_planned_km=[x["km"] for x in s["road_rows"]]==[x["km"] for x in old])
if __name__=="__main__":
    d=json.loads(P.read_text(encoding="utf-8"))
    r=analyze(d);assert r==d["expected"],r
    print(r)
