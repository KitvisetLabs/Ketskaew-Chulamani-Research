import json,itertools
from fractions import Fraction
from pathlib import Path
P=Path(__file__).resolve().parents[1]/"02-Design-and-Architecture/pre_feasibility/kc_temporal_signal_coarsening_model_support_fixture.json"
def analyze(d):
    gs=[set(g) for g in d["groups"]];slots=sorted(set.union(*gs));alloc=[frozenset(z) for k in range(len(slots)+1) for z in itertools.combinations(slots,k)]
    def rate(z):return min(Fraction(len(z&g),len(g)) for g in gs)
    f={k:{z for z in alloc if z<=set(a) and sum(c*len(z&g) for c,g in zip(d["costs"],gs))<=d["budget"]} for k,a in d["worlds"].items()}
    out=[]
    for c in d["cases"]:
        flat=[s for cell in c["cells"] for s in cell]
        if c["models"] is None or set(flat)!={"x","y","z"} or len(flat)!=3:
            out.append(dict(id=c["id"],support=None,cell_best=None,worst=None));continue
        models=[d["models"][k] for k in c["models"]]
        support=[sorted({m[s] for m in models for s in cell}) for cell in c["cells"]]
        best=[max(map(rate,set.intersection(*(f[w] for w in k)))) for k in support]
        out.append(dict(id=c["id"],support=support,cell_best=list(map(str,best)),worst=str(min(best))))
    return out
if __name__=="__main__":
    d=json.loads(P.read_text(encoding="utf-8"));r=analyze(d);assert r==d["expected"],r
    print(r)
