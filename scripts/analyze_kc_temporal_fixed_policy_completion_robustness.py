import json,itertools
from fractions import Fraction
from pathlib import Path
P=Path(__file__).resolve().parents[1]/"02-Design-and-Architecture/pre_feasibility/kc_temporal_fixed_policy_completion_robustness_fixture.json"
def analyze(d):
    gs=[set(g) for g in d["groups"]];slots=sorted(set.union(*gs));alloc=[frozenset(z) for k in range(len(slots)+1) for z in itertools.combinations(slots,k)]
    def rate(z):return min(Fraction(len(z&g),len(g)) for g in gs)
    out=[]
    for c in d["cases"]:
        if c["completions"] is None:
            out.append(dict(id=c["id"],per_completion_best=None,min_of_optima=None,fixed_best=None,fixed_allocations=None));continue
        feasible=[{z for z in alloc if z<=set(a) and sum(cost*len(z&g) for cost,g in zip(d["costs"],gs))<=d["budget"]} for a in c["completions"]]
        opt=[max(map(rate,s)) for s in feasible];common=set.intersection(*feasible)
        out.append(dict(id=c["id"],per_completion_best=list(map(str,opt)),min_of_optima=str(min(opt)),fixed_best=str(max(map(rate,common))),fixed_allocations=len(common)))
    return out
if __name__=="__main__":
    d=json.loads(P.read_text(encoding="utf-8"));r=analyze(d);assert r==d["expected"],r
    print(r)
