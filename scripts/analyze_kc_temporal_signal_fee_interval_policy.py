import json,itertools
from fractions import Fraction
from pathlib import Path
P=Path(__file__).resolve().parents[1]/"02-Design-and-Architecture/pre_feasibility/kc_temporal_signal_fee_interval_policy_fixture.json"
def analyze(d):
    gs=[set(g) for g in d["groups"]];slots=sorted(set.union(*gs));alloc=[frozenset(z) for k in range(len(slots)+1) for z in itertools.combinations(slots,k)]
    def rate(z):return min(Fraction(len(z&g),len(g)) for g in gs)
    out=[]
    for c in d["cases"]:
        bounds=[];fixed=[]
        for sig,fr in c["fees"].items():
            if fr is None:bounds.append(None);fixed.append(None);continue
            feasible=[]
            for fee in range(fr[0],fr[1]+1):
                feasible.append(set.intersection(*({z for z in alloc if z<=set(d["worlds"][w]) and sum(cost*len(z&g) for cost,g in zip(d["costs"],gs))<=d["budget"]-fee} for w in d["support"][sig])))
            rates=[max(map(rate,f)) for f in feasible]
            bounds.append([str(min(rates)),str(max(rates))])
            fixed.append(max(map(rate,set.intersection(*feasible))))
        out.append(dict(id=c["id"],bounds=bounds,fixed_signal_best=[str(v) if v is not None else None for v in fixed],fixed_worst=str(min(fixed)) if all(v is not None for v in fixed) else None))
    return out
if __name__=="__main__":
    d=json.loads(P.read_text(encoding="utf-8"));r=analyze(d);assert r==d["expected"],r
    print(r)
