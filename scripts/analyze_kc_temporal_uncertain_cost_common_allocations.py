import json
from fractions import Fraction
from pathlib import Path
P=Path(__file__).resolve().parents[1]/"02-Design-and-Architecture/pre_feasibility/kc_temporal_uncertain_cost_common_allocations_fixture.json"
def analyze(d):
    a,b=d["group_denominators"];alloc=[(x,y,min(Fraction(x,a),Fraction(y,b))) for x in range(a+1) for y in range(b+1)]
    scenarios=d["paired_cost_scenarios"];high=d["independent_cost_interval"][1];out=[]
    def best(z):return str(max(v for x,y,v in z)) if z else None
    for budget in d["budgets"]:
        caps=[[z for z in alloc if c*z[0]+e*z[1]<=budget] for c,e in scenarios]
        exacts=[[z for z in alloc if c*z[0]+e*z[1]==budget] for c,e in scenarios]
        common=[z for z in alloc if all(z in k for k in caps)]
        common_exact=[z for z in alloc if all(z in k for k in exacts)]
        interval=[z for z in alloc if high*(z[0]+z[1])<=budget]
        out.append(dict(budget=budget,scenario_cap_best=[best(k) for k in caps],scenario_exact_best=[best(k) for k in exacts],common_cap_best=best(common),common_exact_best=best(common_exact),interval_cap_best=best(interval),common_cap_count=len(common),common_exact_count=len(common_exact)))
    return out
if __name__=="__main__":
    d=json.loads(P.read_text(encoding="utf-8"));r=analyze(d);assert r==d["expected"],r
    print(r)
