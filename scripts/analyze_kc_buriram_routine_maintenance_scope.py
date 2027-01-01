import json
from fractions import Fraction
from pathlib import Path
FIXTURE=Path(__file__).resolve().parents[1]/"02-Design-and-Architecture/pre_feasibility/kc_buriram_routine_maintenance_scope_fixture.json"
def analyze():
    d=json.loads(FIXTURE.read_text()); a,b=d["rows"]
    qa,qb=Fraction(a["quantity"]),Fraction(b["quantity"])
    ra,rb=Fraction(a["routine_thb"])/qa,Fraction(b["routine_thb"])/qb
    return dict(same_documentary_quantity=qa==qb,budget_delta=b["routine_thb"]-a["routine_thb"],
                nominal_rates=[ra,rb],rate_ratio=rb/ra,routine_parent_shares=[Fraction(x["routine_thb"],x["parent_thb"]) for x in (a,b)],
                residual_nonroutine_construction=[x["construction_maintenance_thb"]-x["routine_thb"] for x in (a,b)],
                actual_network_length=d["actual_network_length"],actual_spend=d["actual_spend"])
if __name__=="__main__":
    print(analyze())
