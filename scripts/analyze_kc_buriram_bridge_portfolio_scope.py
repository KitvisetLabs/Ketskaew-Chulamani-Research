import json
from fractions import Fraction
from pathlib import Path
FIXTURE=Path(__file__).resolve().parents[1]/"02-Design-and-Architecture/pre_feasibility/kc_buriram_bridge_portfolio_scope_fixture.json"
def analyze():
    d=json.loads(FIXTURE.read_text()); rows=d["rows"]
    total=sum(r["budget_thb"] for r in rows); length=sum(r["quantity_m"] for r in rows)
    rates=[Fraction(r["budget_thb"],r["quantity_m"]) for r in rows]
    return dict(count=len(rows),total=total,length=length,activity_residual=total-d["reported_bridge_activity_thb"],
                project_residual=d["reported_road_activity_thb"]+total-d["reported_parent_project_thb"],
                individual_rates=rates,nominal_pooled=Fraction(total,length),first_budget_share=Fraction(rows[0]["budget_thb"],total),
                first_length_share=Fraction(rows[0]["quantity_m"],length),actual_spend=d["actual_spend"])
if __name__=="__main__":
    print(analyze())
