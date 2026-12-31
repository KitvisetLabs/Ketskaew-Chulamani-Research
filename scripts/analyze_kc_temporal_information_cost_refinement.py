import json,itertools
from fractions import Fraction
from pathlib import Path
P=Path(__file__).resolve().parents[1]/"02-Design-and-Architecture/pre_feasibility/kc_temporal_information_cost_refinement_fixture.json"
def analyze(d):
    gs=[set(g) for g in d["groups"]];slots=sorted(set.union(*gs));alloc=[frozenset(z) for k in range(len(slots)+1) for z in itertools.combinations(slots,k)]
    def rate(z):return min(Fraction(len(z&g),len(g)) for g in gs)
    base=[set(x) for x in d["partitions"]["base"]]
    refines={k:all(any(set(x)<=b for b in base) for x in cells) for k,cells in d["partitions"].items()}
    res={k:[] for k in d["partitions"]}
    for fee in d["fees"]:
        cap=d["budget"]-fee
        feasible={k:{z for z in alloc if z<=set(s["available"]) and sum(c*len(z&g) for c,g in zip(s["costs"],gs))<=cap} for k,s in d["states"].items()}
        for key,cells in d["partitions"].items():
            res[key].append(min(max(map(rate,set.intersection(*(feasible[k] for k in cell)))) for cell in cells))
    def limit(t):
        return {k:max((f for f,v in zip(d["fees"],vals) if v>=t),default=None) for k,vals in res.items()}
    return dict(refines_base=refines,worst_best_by_fee={k:list(map(str,v)) for k,v in res.items()},threshold_quarter_max_tested_fee=limit(Fraction(1,4)),threshold_half_max_tested_fee=limit(Fraction(1,2)),actual=None)
if __name__=="__main__":
    d=json.loads(P.read_text(encoding="utf-8"));r=analyze(d);assert r==d["expected"],r
    print(r)
