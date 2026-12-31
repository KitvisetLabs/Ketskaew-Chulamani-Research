import json
from fractions import Fraction
from pathlib import Path
FIXTURE=Path(__file__).resolve().parents[1]/"02-Design-and-Architecture/pre_feasibility/kc_na_pho_road_portfolio_scope_fixture.json"
def analyze():
    d=json.loads(FIXTURE.read_text())
    rows=d["rows"]
    selected=[r for r in rows if r["road"] in ("BR.4031","BR.5024")]
    def length(rs): return sum(Fraction(str(r["quantity_km"])) for r in rs)
    def budget(rs): return sum(r["budget_thb"] for r in rs)
    total=budget(rows); l=length(rows)
    return dict(row_count=len(rows),total=total,length=l,reconciliation=total-d["reported_activity_total_thb"],
                selected_count=len(selected),selected_budget_share=Fraction(budget(selected),total),
                selected_length_share=length(selected)/l,pooled_nominal_rate=Fraction(total)/l,
                actual_spend=d["actual_spend"])
if __name__=="__main__":
    print(analyze())
