import json,itertools
from fractions import Fraction
from pathlib import Path
P=Path(__file__).resolve().parents[1]/"02-Design-and-Architecture/pre_feasibility/kc_temporal_coarsening_observation_fee_tradeoff_fixture.json"
def analyze(d):
    gs=[set(g) for g in d["groups"]];slots=sorted(set.union(*gs));alloc=[frozenset(z) for k in range(len(slots)+1) for z in itertools.combinations(slots,k)]
    def rate(z):return min(Fraction(len(z&g),len(g)) for g in gs)
    def eval_model(models,cells,fee):
        f={k:{z for z in alloc if z<=set(a) and sum(c*len(z&g) for c,g in zip(d["costs"],gs))<=d["budget"]-fee} for k,a in d["worlds"].items()}
        return min(max(map(rate,set.intersection(*(f[w] for w in {m[s] for m in models for s in cell})))) for cell in cells)
    out={}
    for label,keys in (("single",["M1"]),("ambiguous",["M1","M3"])):
        models=[d["models"][k] for k in keys]
        out[label]={"fine":[str(eval_model(models,[["x"],["y"],["z"]],fee)) for fee in d["fine_fees"]],"coarse":[str(eval_model(models,[["x","z"],["y"]],d["coarse_fee"])) for fee in d["fine_fees"]]}
    out["actual"]=None
    return out
if __name__=="__main__":
    d=json.loads(P.read_text(encoding="utf-8"));r=analyze(d);assert r==d["expected"],r
    print(r)
