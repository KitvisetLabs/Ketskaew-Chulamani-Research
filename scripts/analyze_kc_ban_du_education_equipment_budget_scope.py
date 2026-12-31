import json
from fractions import Fraction
from pathlib import Path

def load():
    p=Path(__file__).resolve().parents[1]/"02-Design-and-Architecture/pre_feasibility/kc_ban_du_education_equipment_budget_scope_fixture.json"
    return json.loads(p.read_text(encoding="utf-8"))

def analyze(data):
    rows=data["source"]["rows"]
    local=[r for r in rows if r["tambon"]=="Ban Du"]
    units={kind:{Fraction(r["amount"],r["n"]) for r in rows if r["kind"]==kind} for kind in {r["kind"] for r in rows}}
    return {"local_units":sum(r["n"] for r in local),"local_total":sum(r["amount"] for r in local),
            "unit_rates":units,"mixed_ratio":Fraction(sum(r["amount"] for r in local),sum(r["n"] for r in local)),
            "actual_spend":None,"actual_site_equipment":None}

if __name__=="__main__":
    print(analyze(load()))
