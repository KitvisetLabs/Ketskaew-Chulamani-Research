import json
from fractions import Fraction
from pathlib import Path
FIXTURE=Path(__file__).resolve().parents[1]/"02-Design-and-Architecture/pre_feasibility/kc_buriram_basic_development_reconciliation_fixture.json"
def analyze():
    d=json.loads(FIXTURE.read_text()); groups={}
    for role,reported in d["reported_activity_totals"].items():
        rows=[r for r in d["rows"] if r["role"]==role]; total=sum(r["budget_thb"] for r in rows)
        groups[role]=(total,total-reported)
    total=sum(x[0] for x in groups.values())
    bridges=[r for r in d["rows"] if r["role"]=="medium_bridges"]
    length=sum(r["quantity"] for r in bridges)
    known=groups["road_standard"][0]+groups["medium_bridges"][0]
    return dict(groups=groups,total=total,output_residual=total-d["reported_output_thb"],
        initial_residual=d["reported_output_thb"]-known,bridge_length=length,
        bridge_nominal_rate=Fraction(groups["medium_bridges"][0],length),actual_spend=d["actual_spend"])
if __name__=="__main__":
    print(analyze())
