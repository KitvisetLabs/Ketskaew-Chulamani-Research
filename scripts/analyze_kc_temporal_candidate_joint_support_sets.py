import json,itertools
from fractions import Fraction
from pathlib import Path
P=Path(__file__).resolve().parents[1]/"02-Design-and-Architecture/pre_feasibility/kc_temporal_candidate_joint_support_sets_fixture.json"
def analyze(d):
    gs=[set(g) for g in d["groups"]];slots=sorted(set.union(*gs));alloc=[frozenset(z) for k in range(len(slots)+1) for z in itertools.combinations(slots,k)]
    def rate(z):return min(Fraction(len(z&g),len(g)) for g in gs)
    def feasible(pair):
        w,fee=pair;s=d["world_models"][w]
        return {z for z in alloc if z<=set(s["available"]) and sum(c*len(z&g) for c,g in zip(s["costs"],gs))<=d["budget"]-fee}
    out=[]
    for c in d["cases"]:
        if c["support_sets"] is None:
            out.append(dict(id=c["id"],support_optima=None,revealed_support_worst_best=None,unrevealed_common_best=None,unrevealed_common_count=None));continue
        f=[set.intersection(*(feasible(p) for p in ss)) for ss in c["support_sets"]]
        v=[max(map(rate,s)) for s in f];common=set.intersection(*f)
        out.append(dict(id=c["id"],support_optima=list(map(str,v)),revealed_support_worst_best=str(min(v)),unrevealed_common_best=str(max(map(rate,common))),unrevealed_common_count=len(common)))
    return out
if __name__=="__main__":
    d=json.loads(P.read_text(encoding="utf-8"));r=analyze(d);assert r==d["expected"],r
    print(r)
