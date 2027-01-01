import json,itertools
from fractions import Fraction
from pathlib import Path
P=Path(__file__).resolve().parents[1]/"02-Design-and-Architecture/pre_feasibility/kc_temporal_independent_availability_policy_fixture.json"
def analyze(d):
    gs=[set(g) for g in d["groups"]];slots=sorted(set.union(*gs));alloc=[frozenset(z) for k in range(len(slots)+1) for z in itertools.combinations(slots,k)]
    def rate(z):return min(Fraction(len(z&g),len(g)) for g in gs)
    def feasible(a,costs,fee):return {z for z in alloc if z<=set(a) and sum(c*len(z&g) for c,g in zip(costs,gs))<=d["budget"]-fee}
    k=d["known"];known=feasible(k["available"],k["costs"],k["fee"]);e=d["expected_manifest"];out=dict(set_projection=0,exact_typed_policy=0,strict_manifest=0,loose_fixed=[],strict_fixed=[])
    for c in d["cases"]:
        f=c["fields"];policy=all(k in f and type(f[k]) is type(e[k]) and f[k]==e[k] for k in ("source","version","policy"))
        out["exact_typed_policy"]+=policy
        a=f.get("available")
        if a is None:out["loose_fixed"].append(None);out["strict_fixed"].append(None);continue
        out["set_projection"]+=set(a)==set(e["available"])
        strict=policy and f==e;out["strict_manifest"]+=strict
        val=str(max(map(rate,known&feasible(a,d["candidate_costs"],d["candidate_fee"]))))
        out["loose_fixed"].append(val);out["strict_fixed"].append(val if strict else None)
    return out
if __name__=="__main__":
    d=json.loads(P.read_text(encoding="utf-8"));r=analyze(d);assert r==d["expected"],r
    print(r)
