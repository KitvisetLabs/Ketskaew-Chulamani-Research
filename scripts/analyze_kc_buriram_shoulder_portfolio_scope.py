import json
from fractions import Fraction
from pathlib import Path
FIXTURE=Path(__file__).resolve().parents[1]/"02-Design-and-Architecture/pre_feasibility/kc_buriram_shoulder_portfolio_scope_fixture.json"
def analyze():
    d=json.loads(FIXTURE.read_text()); rows=d["rows"]
    total=sum(r["budget_thb"] for r in rows); places=sum(r["quantity_place"] for r in rows)
    branch=next(r for r in rows if r["road"]=="BR.5045")
    prior=d["prior_community_br5045"]
    return dict(row_count=len(rows),total=total,places=places,residual=total-d["reported_shoulder_activity_thb"],
                per_row=Fraction(total,len(rows)),per_place=Fraction(total,places),branch_rate=Fraction(branch["budget_thb"],branch["quantity_place"]),
                prior_community_rate=Fraction(prior["budget_thb"],prior["quantity_place"]),
                actual_spend=d["actual_spend"])
if __name__=="__main__":
    print(analyze())
