import json,itertools
from fractions import Fraction
from pathlib import Path
P=Path(__file__).resolve().parents[1]/"02-Design-and-Architecture/pre_feasibility/kc_temporal_missing_support_count_bounds_fixture.json"
def analyze(d):
    gs=[set(g) for g in d["groups"]];slots=sorted(set.union(*gs));alloc=[frozenset(z) for k in range(len(slots)+1) for z in itertools.combinations(slots,k)]
    def rate(z):return min(Fraction(len(z&g),len(g)) for g in gs)
    def best(w):
        s=d["models"][w]
        return max(rate(z) for z in alloc if z<=set(s["available"]) and sum(c*len(z&g) for c,g in zip(s["costs"],gs))<=d["budget"]-s["fee"])
    scores={w:best(w) for w in d["models"]};out=[]
    for c in d["cases"]:
        if c["missing_count"] is None or c["candidate_ids"] is None:
            out.append(dict(id=c["id"],support_count=None,bounds=None,exact=None));continue
        lo,hi=c["missing_count"]
        vals=[min(scores[w] for w in d["known"]+list(extra)) for n in range(lo,hi+1) for extra in itertools.combinations(c["candidate_ids"],n)]
        out.append(dict(id=c["id"],support_count=len(vals),bounds=[str(min(vals)),str(max(vals))],exact=str(min(vals)) if min(vals)==max(vals) else None))
    return out
if __name__=="__main__":
    d=json.loads(P.read_text(encoding="utf-8"));r=analyze(d);assert r==d["expected"],r
    print(r)
