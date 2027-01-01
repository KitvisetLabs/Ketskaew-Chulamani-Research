import json
from fractions import Fraction
from pathlib import Path
FIXTURE=Path(__file__).resolve().parents[1]/"02-Design-and-Architecture/pre_feasibility/kc_buriram_safety_parent_reconciliation_fixture.json"
def analyze():
    d=json.loads(FIXTURE.read_text()); lighting=d["lighting_rows"]; prior=d["prior_groups"]
    ltotal=sum(r["budget_thb"] for r in lighting); lplaces=sum(r["quantity_place"] for r in lighting)
    total=ltotal+sum(r["budget_thb"] for r in prior)
    places=lplaces+sum(r["quantity_place"] for r in prior)
    count=len(lighting)+sum(r["row_count"] for r in prior)
    return dict(lighting_total=ltotal,lighting_places=lplaces,lighting_residual=ltotal-d["reported_lighting_thb"],
                total=total,parent_residual=total-d["reported_parent_thb"],activities=1+sum(r["activities"] for r in prior),rows=count,
                nominal_places=places,lighting_share=Fraction(ltotal,total),actual_spend=d["actual_spend"])
if __name__=="__main__":
    print(analyze())
