import json
from fractions import Fraction
from pathlib import Path

def load():
    p=Path(__file__).resolve().parents[1]/"02-Design-and-Architecture/pre_feasibility/kc_ban_ku_plan_edition_governance_scope_fixture.json"
    return json.loads(p.read_text(encoding="utf-8"))

def analyze(data):
    a,b=data["editions"]
    fields=("village_water_self_management","ponds","streams")
    return {"same_plan_horizon":a["period_be"]==b["period_be"],
            "matching_counts":sum(a[k]==b[k] for k in fields),
            "ponds_per_village_proxy":Fraction(a["ponds"],a["village_water_self_management"]),
            "observed_unique_ponds":None,"owner_site_water":None,"owner_site_consent":None}

if __name__=="__main__":
    print(analyze(load()))
