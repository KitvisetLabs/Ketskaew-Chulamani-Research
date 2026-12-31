import json
from fractions import Fraction
from pathlib import Path
FIXTURE=Path(__file__).resolve().parents[1]/"02-Design-and-Architecture/pre_feasibility/kc_buriram_safety_activity_scope_fixture.json"
def analyze():
    d=json.loads(FIXTURE.read_text()); groups={}
    for role,reported in d["reported_activity_totals"].items():
        rows=[r for r in d["rows"] if r["role"]==role]
        total=sum(r["budget_thb"] for r in rows); places=sum(r["quantity_place"] for r in rows)
        groups[role]=(total,places,total-reported,Fraction(total,places))
    total=sum(x[0] for x in groups.values()); places=sum(x[1] for x in groups.values())
    return dict(groups=groups,selected_total=total,selected_places=places,nominal_pooled=Fraction(total,places),
                selected_parent_share=Fraction(total,d["parent_safety_project_thb"]),actual_spend=d["actual_spend"])
if __name__=="__main__":
    print(analyze())
