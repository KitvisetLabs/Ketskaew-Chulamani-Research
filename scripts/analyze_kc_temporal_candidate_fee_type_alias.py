import json,itertools
from fractions import Fraction
from pathlib import Path
P=Path(__file__).resolve().parents[1]/"02-Design-and-Architecture/pre_feasibility/kc_temporal_candidate_fee_type_alias_fixture.json"
def analyze(d):
    gs=[set(g) for g in d["groups"]];slots=sorted(set.union(*gs));alloc=[frozenset(z) for k in range(len(slots)+1) for z in itertools.combinations(slots,k)]
    def rate(z):return min(Fraction(len(z&g),len(g)) for g in gs)
    def feasible(s):return {z for z in alloc if z<=set(s["available"]) and sum(c*len(z&g) for c,g in zip(s["costs"],gs))<=d["budget"]-s["fee"]}
    known=feasible(d["known"]);e=d["expected_candidate"];out=dict(loose_projection=0,exact_fee_int=0,strict_manifest=0,loose_fixed=[],strict_fixed=[])
    for c in d["cases"]:
        f=json.loads(c["raw"]);p={k:f.get(k,v) for k,v in e.items()};p["fee"]=int(p["fee"]);loose=p==e
        exact=type(f.get("fee")) is int and f["fee"]==e["fee"];strict=exact and f==e
        val=str(max(map(rate,known&feasible(p))))
        out["loose_projection"]+=loose;out["exact_fee_int"]+=exact;out["strict_manifest"]+=strict;out["loose_fixed"].append(val);out["strict_fixed"].append(val if strict else None)
    return out
if __name__=="__main__":
    d=json.loads(P.read_text(encoding="utf-8"));r=analyze(d);assert r==d["expected"],r
    print(r)
