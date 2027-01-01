import json,itertools
from fractions import Fraction
from pathlib import Path
P=Path(__file__).resolve().parents[1]/"02-Design-and-Architecture/pre_feasibility/kc_temporal_signal_completion_association_fixture.json"
def analyze(d):
    gs=[set(g) for g in d["groups"]];slots=sorted(set.union(*gs));alloc=[frozenset(z) for k in range(len(slots)+1) for z in itertools.combinations(slots,k)]
    def rate(z):return min(Fraction(len(z&g),len(g)) for g in gs)
    feasible={k:{z for z in alloc if z<=set(a) and sum(c*len(z&g) for c,g in zip(d["costs"],gs))<=d["budget"]} for k,a in d["worlds"].items()}
    out=[]
    for c in d["cases"]:
        assoc=list(c["signals"].values());unknown=any(w is None for w in assoc);known={k for w in assoc if w is not None for k in w}
        if (not unknown and known!=set(feasible)) or not known<=set(feasible) or any(w==[] for w in assoc):
            out.append(dict(id=c["id"],signal_best=None,worst_best=None));continue
        vals=[None if w is None else max(map(rate,set.intersection(*(feasible[k] for k in w)))) for w in assoc]
        out.append(dict(id=c["id"],signal_best=[str(v) if v is not None else None for v in vals],worst_best=str(min(vals)) if not unknown else None))
    return out
if __name__=="__main__":
    d=json.loads(P.read_text(encoding="utf-8"));r=analyze(d);assert r==d["expected"],r
    print(r)
