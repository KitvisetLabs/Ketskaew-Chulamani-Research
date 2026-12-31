import json
from fractions import Fraction
from pathlib import Path
FIXTURE=Path(__file__).resolve().parents[1]/"02-Design-and-Architecture/pre_feasibility/kc_buriram_maintenance_equipment_scope_fixture.json"
def analyze():
    d=json.loads(FIXTURE.read_text()); groups={}
    for category,reported in d["reported_categories"].items():
        rows=[r for r in d["rows"] if r["category"]==category]
        total=sum(r["budget_thb"] for r in rows); q=sum(r["quantity"] for r in rows)
        groups[category]=(total,q,total-reported)
    total=sum(x[0] for x in groups.values())
    return dict(groups=groups,total=total,equipment_residual=total-d["reported_equipment_thb"],
        parent_residual=total+d["reported_construction_thb"]-d["reported_parent_thb"],
        trimmer_nominal_per_machine=Fraction(groups["household"][0],groups["household"][1]),
        actual_stock=d["actual_stock"],actual_spend=d["actual_spend"])
if __name__=="__main__":
    print(analyze())
