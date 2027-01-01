import json
from fractions import Fraction
from pathlib import Path
FIXTURE=Path(__file__).resolve().parents[1]/"02-Design-and-Architecture/pre_feasibility/kc_na_pho_road_role_rate_comparison_fixture.json"
def analyze():
    data=json.loads(FIXTURE.read_text())
    rows=data["sources"]
    explicit=[r for r in rows if r["year_be"]==2566 and r["edition"]=="item"]
    rates=[Fraction(r["budget_thb"])/Fraction(str(r["quantity"])) for r in explicit]
    refs=[r for r in rows if r["year_be"]==2566 and r["road"]=="BR.4031"]
    total=sum(r["budget_thb"] for r in explicit)
    length=sum(Fraction(str(r["quantity"])) for r in explicit)
    return dict(br4031_document_rows=len(refs),br4031_naive_sum=sum(r["budget_thb"] for r in refs),rates=rates,
                nominal_mean=sum(rates)/len(rates),nominal_pooled=Fraction(total)/length,
                historical_role_unit_ratio=None,actual_spend=data["actual_spend"])
if __name__=="__main__":
    print(analyze())
