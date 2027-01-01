import json
from fractions import Fraction
from pathlib import Path
P=Path(__file__).resolve().parents[1]/"02-Design-and-Architecture/pre_feasibility/kc_temporal_unequal_cost_exact_cap_fixture.json"
def analyze(d):
    a,b=d["group_denominators"];ca,cb=d["costs"];t=Fraction(d["threshold"]);ef=[];er=[];cf=[];cr=[];empty=[];selected={}
    all_alloc=[(ca*x+cb*y,min(Fraction(x,a),Fraction(y,b))) for x in range(a+1) for y in range(b+1)]
    for budget in d["budgets"]:
        exact=[v for cost,v in all_alloc if cost==budget];cap=[v for cost,v in all_alloc if cost<=budget]
        if not exact:empty.append(budget)
        elif max(exact)>=t:ef.append(budget)
        if exact and min(exact)>=t:er.append(budget)
        if max(cap)>=t:cf.append(budget)
        if min(cap)>=t:cr.append(budget)
        if str(budget) in d["expected"]["selected_budget_results"]:
            selected[str(budget)]=[str(max(exact)) if exact else None,str(min(exact)) if exact else None,str(max(cap)),str(min(cap))]
    return dict(exact_feasible_budgets=ef,exact_robust_budgets=er,cap_feasible_min=min(cf),cap_robust_budgets=cr,exact_empty_budgets=empty,selected_budget_results=selected,actual=None)
if __name__=="__main__":
    d=json.loads(P.read_text(encoding="utf-8"));r=analyze(d);assert r==d["expected"],r
    print(r)
