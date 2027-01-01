import json
from fractions import Fraction
from pathlib import Path
FIXTURE=Path(__file__).resolve().parents[1]/"02-Design-and-Architecture/pre_feasibility/kc_buriram_safety_bridge_widening_scope_fixture.json"
def analyze():
    d=json.loads(FIXTURE.read_text()); groups={}
    for role,reported in d["reported_activity_totals"].items():
        rows=[r for r in d["rows"] if r["role"]==role]
        total=sum(r["budget_thb"] for r in rows); places=sum(r["quantity_place"] for r in rows)
        groups[role]=(len(rows),total,places,total-reported,Fraction(total,places))
    selected=[r for r in d["rows"] if r["road"]=="BR.4032"]
    return dict(groups=groups,rows=len(d["rows"]),distinct_codes=len({r["road"] for r in d["rows"]}),
                selected_budget=sum(r["budget_thb"] for r in selected),selected_quantity=sum(r["quantity_place"] for r in selected),
                selected_roles=len({r["role"] for r in selected}),actual_spend=d["actual_spend"])
if __name__=="__main__":
    print(analyze())
