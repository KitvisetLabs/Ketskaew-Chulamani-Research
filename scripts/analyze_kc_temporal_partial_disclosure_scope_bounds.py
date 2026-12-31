import json,itertools
from fractions import Fraction
from pathlib import Path
P=Path(__file__).resolve().parents[1]/"02-Design-and-Architecture/pre_feasibility/kc_temporal_partial_disclosure_scope_bounds_fixture.json"
def analyze(d):
    gs=[set(g) for g in d["groups"]];slots=sorted(set.union(*gs));alloc=[frozenset(z) for k in range(len(slots)+1) for z in itertools.combinations(slots,k)]
    def rate(z):return min(Fraction(len(z&g),len(g)) for g in gs)
    def best(w,fee):
        s=d["models"][w];return max(rate(z) for z in alloc if z<=set(s["available"]) and sum(c*len(z&g) for c,g in zip(s["costs"],gs))<=d["budget"]-s["fee"]-fee)
    out=[]
    for c in d["cases"]:
        vals={}
        for w,interval in c["extra_fees"].items():
            if interval is None:vals[w]=None;continue
            rates=[best(w,f) for f in range(interval[0],interval[1]+1)]
            vals[w]=(min(rates),max(rates))
        complete=c["scope_complete"] and set(vals)==set(d["models"]) and all(v is not None for v in vals.values())
        bounds=[min(v[i] for v in vals.values()) for i in (0,1)] if complete else None
        out.append(dict(id=c["id"],per_support_bounds={k:list(map(str,v)) if v is not None else None for k,v in vals.items()},global_bounds=list(map(str,bounds)) if bounds is not None else None,global_exact=str(bounds[0]) if bounds is not None and bounds[0]==bounds[1] else None))
    return out
if __name__=="__main__":
    d=json.loads(P.read_text(encoding="utf-8"));r=analyze(d);assert r==d["expected"],r
    print(r)
