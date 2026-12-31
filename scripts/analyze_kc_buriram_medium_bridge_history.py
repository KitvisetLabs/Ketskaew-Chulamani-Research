import json
from pathlib import Path
from fractions import Fraction
P=Path(__file__).resolve().parents[1]/"02-Design-and-Architecture/pre_feasibility/kc_buriram_medium_bridge_history_fixture.json"
def analyze(d):
    lengths=[]; budgets=[]; residuals=[]
    for s in d["sources"]:
        lengths.append(sum(r["quantity_m"] for r in s["rows"]))
        budgets.append(sum(r["budget_thb"] for r in s["rows"]))
        residuals.append(s["activity_budget"]-budgets[-1])
    rates=[Fraction(b,l) for b,l in zip(budgets,lengths)]
    a,b=[s["rows"][1] for s in d["sources"]]
    return dict(planned_length_m=lengths,planned_budgets=budgets,residuals=residuals,ratio=str(rates[1]/rates[0]),same_district_distinct_labels=a["district"]==b["district"] and a["label"]!=b["label"])
if __name__=="__main__":
    d=json.loads(P.read_text(encoding="utf-8"))
    r=analyze(d)
    assert r==d["expected"],r
    print(r)
