import json,itertools
from fractions import Fraction
from pathlib import Path
P=Path(__file__).resolve().parents[1]/"02-Design-and-Architecture/pre_feasibility/kc_temporal_candidate_multiplicity_scope_fixture.json"
def analyze(d):
    gs=[set(g) for g in d["groups"]];slots=sorted(set.union(*gs));alloc=[frozenset(z) for k in range(len(slots)+1) for z in itertools.combinations(slots,k)]
    def rate(z):return min(Fraction(len(z&g),len(g)) for g in gs)
    f={w:{z for z in alloc if z<=set(s["available"]) and sum(c*len(z&g) for c,g in zip(s["costs"],gs))<=d["budget"]-s["fee"]} for w,s in d["models"].items()}
    out=[]
    for c in d["cases"]:
        if c["candidates"] is None:
            out.append(dict(id=c["id"],raw_combinations=None,distinct_cardinality_sets=None,strict_fixed_lower=None));continue
        cs=c["candidates"];n=c["count"];raw=list(itertools.combinations(cs,n));distinct={frozenset(x) for x in raw if len(set(x))==n}
        lower=None
        if len(set(cs))==len(cs) and distinct:
            common=set.intersection(*(set.intersection(*(f[w] for w in d["known"]+list(x))) for x in distinct));lower=str(max(map(rate,common)))
        out.append(dict(id=c["id"],raw_combinations=len(raw),distinct_cardinality_sets=len(distinct),strict_fixed_lower=lower))
    return out
if __name__=="__main__":
    d=json.loads(P.read_text(encoding="utf-8"));r=analyze(d);assert r==d["expected"],r
    print(r)
