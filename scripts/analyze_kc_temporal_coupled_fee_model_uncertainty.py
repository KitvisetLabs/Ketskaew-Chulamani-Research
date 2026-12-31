import json,itertools
from fractions import Fraction
from pathlib import Path
P=Path(__file__).resolve().parents[1]/"02-Design-and-Architecture/pre_feasibility/kc_temporal_coupled_fee_model_uncertainty_fixture.json"
def analyze(d):
    gs=[set(g) for g in d["groups"]];slots=sorted(set.union(*gs));alloc=[frozenset(z) for k in range(len(slots)+1) for z in itertools.combinations(slots,k)]
    def rate(z):return min(Fraction(len(z&g),len(g)) for g in gs)
    def feasible(pair):
        w,fee=pair;s=d["world_models"][w]
        return {z for z in alloc if z<=set(s["available"]) and sum(c*len(z&g) for c,g in zip(s["costs"],gs))<=d["budget"]-fee}
    coupled=[feasible(p) for p in d["coupled_pairs"]]
    independent=[feasible(p) for p in itertools.product(sorted(d["world_models"]),sorted({p[1] for p in d["coupled_pairs"]}))]
    c=set.intersection(*coupled);i=set.intersection(*independent)
    return dict(coupled_scenario_best=[str(max(map(rate,f))) for f in coupled],coupled_common_best=str(max(map(rate,c))),coupled_common_count=len(c),independent_scenario_best=[str(max(map(rate,f))) for f in independent],independent_common_best=str(max(map(rate,i))),independent_common_count=len(i),actual=None)
if __name__=="__main__":
    d=json.loads(P.read_text(encoding="utf-8"));r=analyze(d);assert r==d["expected"],r
    print(r)
