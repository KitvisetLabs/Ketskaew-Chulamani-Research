import json,itertools
from fractions import Fraction
from pathlib import Path
P=Path(__file__).resolve().parents[1]/"02-Design-and-Architecture/pre_feasibility/kc_temporal_candidate_metadata_conflict_fixture.json"
def analyze(d):
    gs=[set(g) for g in d["groups"]];slots=sorted(set.union(*gs));alloc=[frozenset(z) for k in range(len(slots)+1) for z in itertools.combinations(slots,k)]
    def rate(z):return min(Fraction(len(z&g),len(g)) for g in gs)
    def feasible(s):return {z for z in alloc if z<=set(s["available"]) and sum(c*len(z&g) for c,g in zip(s["costs"],gs))<=d["budget"]-s["fee"]}
    known=feasible(d["known"]);out=[]
    for c in d["cases"]:
        m={r["id"]:r for r in c["rows"]};candidate=m.get(d["expected_candidate"]["id"])
        val=str(max(map(rate,known&feasible(candidate)))) if candidate is not None else None
        strict=val if c["rows"]==[d["expected_candidate"]] else None
        out.append(dict(id=c["id"],last_wins_fixed=val,strict_fixed=strict))
    return out
if __name__=="__main__":
    d=json.loads(P.read_text(encoding="utf-8"));r=analyze(d);assert r==d["expected"],r
    print(r)
