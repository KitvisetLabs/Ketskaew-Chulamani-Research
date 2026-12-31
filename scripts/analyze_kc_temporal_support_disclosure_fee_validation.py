import json,itertools
from fractions import Fraction
from pathlib import Path
P=Path(__file__).resolve().parents[1]/"02-Design-and-Architecture/pre_feasibility/kc_temporal_support_disclosure_fee_validation_fixture.json"
def analyze(d):
    gs=[set(g) for g in d["groups"]];slots=sorted(set.union(*gs));alloc=[frozenset(z) for k in range(len(slots)+1) for z in itertools.combinations(slots,k)]
    def rate(z):return min(Fraction(len(z&g),len(g)) for g in gs)
    def feasible(w,fee):
        s=d["models"][w];return {z for z in alloc if z<=set(s["available"]) and sum(c*len(z&g) for c,g in zip(s["costs"],gs))<=d["budget"]-s["fee"]-fee}
    fixed=str(max(map(rate,set.intersection(*(feasible(w,0) for w in d["models"])))))
    out=[]
    for c in d["cases"]:
        if c["fee"] is None or set(c["disclosed"])!=set(d["models"]):
            out.append(dict(id=c["id"],per_support=None,disclosed_worst=None,fixed_without_disclosure=fixed));continue
        v=[max(map(rate,feasible(w,c["fee"]))) for w in c["disclosed"]]
        out.append(dict(id=c["id"],per_support=list(map(str,v)),disclosed_worst=str(min(v)),fixed_without_disclosure=fixed))
    return out
if __name__=="__main__":
    d=json.loads(P.read_text(encoding="utf-8"));r=analyze(d);assert r==d["expected"],r
    print(r)
