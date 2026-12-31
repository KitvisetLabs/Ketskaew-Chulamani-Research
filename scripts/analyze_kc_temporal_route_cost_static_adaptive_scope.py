import json,itertools
from fractions import Fraction
from pathlib import Path
P=Path(__file__).resolve().parents[1]/"02-Design-and-Architecture/pre_feasibility/kc_temporal_route_cost_static_adaptive_scope_fixture.json"
def analyze(d):
    gs=[set(g) for g in d["groups"]];slots=sorted(set.union(*gs));all_sets=[frozenset(x) for k in range(len(slots)+1) for x in itertools.combinations(slots,k)]
    def rate(z):return min(Fraction(len(z&g),len(g)) for g in gs)
    def best(sets):return max(map(rate,sets)) if sets is not None else None
    def fmt(v):return str(v) if v is not None else None
    out=[]
    for s in d["scenarios"]:
        feasible=[]
        for e in s["states"]:
            if e["available"] is None:feasible.append(None);continue
            feasible.append({z for z in all_sets if z<=set(e["available"]) and sum(c*len(z&g) for c,g in zip(e["costs"],gs))<=d["budget"]})
        rates=list(map(best,feasible));known=all(x is not None for x in feasible)
        common=set.intersection(*feasible) if known else None
        out.append(dict(id=s["id"],state_best=list(map(fmt,rates)),adaptive_worst_best=fmt(min(rates)) if known else None,static_common_best=fmt(best(common)),static_common_count=len(common) if known else None))
    return out
if __name__=="__main__":
    d=json.loads(P.read_text(encoding="utf-8"));r=analyze(d);assert r==d["expected"],r
    print(r)
