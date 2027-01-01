import json,itertools
from fractions import Fraction
from pathlib import Path
P=Path(__file__).resolve().parents[1]/"02-Design-and-Architecture/pre_feasibility/kc_temporal_signal_specific_fee_scope_fixture.json"
def analyze(d):
    gs=[set(g) for g in d["groups"]];slots=sorted(set.union(*gs));alloc=[frozenset(z) for k in range(len(slots)+1) for z in itertools.combinations(slots,k)]
    def rate(z):return min(Fraction(len(z&g),len(g)) for g in gs)
    out=[]
    for c in d["cases"]:
        if c["models"] is None:out.append(dict(id=c["id"],signal_best=None,worst=None));continue
        ms=[d["models"][k] for k in c["models"]];vals=[]
        for sig,fee in c["fees"].items():
            if fee is None:vals.append(None);continue
            support={m[sig] for m in ms};f=[{z for z in alloc if z<=set(d["worlds"][w]) and sum(cost*len(z&g) for cost,g in zip(d["costs"],gs))<=d["budget"]-fee} for w in support]
            vals.append(max(map(rate,set.intersection(*f))))
        out.append(dict(id=c["id"],signal_best=[str(v) if v is not None else None for v in vals],worst=str(min(vals)) if all(v is not None for v in vals) else None))
    return out
if __name__=="__main__":
    d=json.loads(P.read_text(encoding="utf-8"));r=analyze(d);assert r==d["expected"],r
    print(r)
