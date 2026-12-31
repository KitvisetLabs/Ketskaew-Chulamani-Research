import json
from fractions import Fraction
from pathlib import Path
P=Path(__file__).resolve().parents[1]/"02-Design-and-Architecture/pre_feasibility/kc_temporal_hypothetical_budget_maxmin_fixture.json"
def analyze(d):
    a,b=d["group_denominators"];t=Fraction(d["threshold"])
    best=[];worst=[];counts=[];feas=[];robust=[]
    for budget in d["budgets"]:
        v=[min(Fraction(x,a),Fraction(y,b)) for x in range(a+1) for y in range(b+1) if x+y==budget]
        counts.append(len(v));best.append(str(max(v)));worst.append(str(min(v)))
        feas.append(max(v)>=t);robust.append(min(v)>=t)
    return dict(budgets=d["budgets"],allocation_counts=counts,best_min_group=best,worst_min_group=worst,threshold_feasible=feas,threshold_robust=robust,minimum_budget_feasible=min(b for b,x in zip(d["budgets"],feas) if x),minimum_budget_robust=min(b for b,x in zip(d["budgets"],robust) if x),actual=None)
if __name__=="__main__":
    d=json.loads(P.read_text(encoding="utf-8"));r=analyze(d);assert r==d["expected"],r
    print(r)
