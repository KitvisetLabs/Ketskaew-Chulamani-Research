import json,itertools
from fractions import Fraction
from pathlib import Path
P=Path(__file__).resolve().parents[1]/"02-Design-and-Architecture/pre_feasibility/kc_temporal_missing_count_policy_intersection_fixture.json"
def analyze(d):
    gs=[set(g) for g in d["groups"]];slots=sorted(set.union(*gs));alloc=[frozenset(z) for k in range(len(slots)+1) for z in itertools.combinations(slots,k)]
    def rate(z):return min(Fraction(len(z&g),len(g)) for g in gs)
    f={w:{z for z in alloc if z<=set(s["available"]) and sum(c*len(z&g) for c,g in zip(s["costs"],gs))<=d["budget"]-s["fee"]} for w,s in d["models"].items()}
    out=[]
    for c in d["cases"]:
        if c["candidate_ids"] is None or c["missing_count"] is None:
            out.append(dict(id=c["id"],support_count=None,per_support_min_bounds=None,per_support_fixed_bounds=None,common_across_candidates=None));continue
        lo,hi=c["missing_count"];sets=[d["known"]+list(extra) for n in range(lo,hi+1) for extra in itertools.combinations(c["candidate_ids"],n)]
        adaptive=[min(max(map(rate,f[w])) for w in s) for s in sets];common=[set.intersection(*(f[w] for w in s)) for s in sets]
        fixed=[max(map(rate,z)) for z in common]
        bounds=lambda v:[str(min(v)),str(max(v))]
        out.append(dict(id=c["id"],support_count=len(sets),per_support_min_bounds=bounds(adaptive),per_support_fixed_bounds=bounds(fixed),common_across_candidates=str(max(map(rate,set.intersection(*common))))))
    return out
if __name__=="__main__":
    d=json.loads(P.read_text(encoding="utf-8"));r=analyze(d);assert r==d["expected"],r
    print(r)
