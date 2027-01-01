import json,itertools
from fractions import Fraction
from pathlib import Path
P=Path(__file__).resolve().parents[1]/"02-Design-and-Architecture/pre_feasibility/kc_temporal_association_model_ambiguity_fixture.json"
def analyze(d):
    gs=[set(g) for g in d["groups"]];slots=sorted(set.union(*gs));alloc=[frozenset(z) for k in range(len(slots)+1) for z in itertools.combinations(slots,k)]
    def rate(z):return min(Fraction(len(z&g),len(g)) for g in gs)
    f={k:{z for z in alloc if z<=set(a) and sum(c*len(z&g) for c,g in zip(d["costs"],gs))<=d["budget"]} for k,a in d["worlds"].items()}
    out=[]
    for c in d["cases"]:
        if c["models"] is None:
            out.append(dict(id=c["id"],model_best=None,min_of_model_optima=None,signal_common_best=None,common_policy_worst=None));continue
        models=[d["models"][k] for k in c["models"]]
        best=[min(max(map(rate,f[w])) for w in m.values()) for m in models]
        common=[max(map(rate,set.intersection(*(f[m[s]] for m in models)))) for s in models[0]]
        out.append(dict(id=c["id"],model_best=list(map(str,best)),min_of_model_optima=str(min(best)),signal_common_best=list(map(str,common)),common_policy_worst=str(min(common))))
    return out
if __name__=="__main__":
    d=json.loads(P.read_text(encoding="utf-8"));r=analyze(d);assert r==d["expected"],r
    print(r)
