import json
from fractions import Fraction
from pathlib import Path
FIXTURE=Path(__file__).resolve().parents[1]/"02-Design-and-Architecture/pre_feasibility/kc_buriram_risk_portfolio_scope_fixture.json"
def analyze():
    d=json.loads(FIXTURE.read_text()); rows=d["rows"]
    total=sum(r["budget_thb"] for r in rows); places=sum(r["quantity_place"] for r in rows)
    sel=[r for r in rows if r["road"] in ("BR.5024","BR.5030")]
    st=sum(r["budget_thb"] for r in sel); sp=sum(r["quantity_place"] for r in sel)
    return dict(row_count=len(rows),total=total,places=places,residual=total-d["reported_risk_activity_thb"],
                per_row=Fraction(total,len(rows)),per_place=Fraction(total,places),selected_budget=st,selected_places=sp,
                selected_budget_share=Fraction(st,total),selected_place_share=Fraction(sp,places),actual_spend=d["actual_spend"])
if __name__=="__main__":
    print(analyze())
