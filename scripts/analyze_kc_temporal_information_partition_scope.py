import json,itertools
from fractions import Fraction
from pathlib import Path
P=Path(__file__).resolve().parents[1]/"02-Design-and-Architecture/pre_feasibility/kc_temporal_information_partition_scope_fixture.json"
def analyze(d):
    gs=[set(g) for g in d["groups"]];slots=sorted(set.union(*gs));alloc=[frozenset(z) for k in range(len(slots)+1) for z in itertools.combinations(slots,k)]
    def rate(z):return min(Fraction(len(z&g),len(g)) for g in gs)
    feasible={k:{z for z in alloc if z<=set(s["available"]) and sum(c*len(z&g) for c,g in zip(s["costs"],gs))<=d["budget"]} for k,s in d["states"].items()}
    out=[]
    for p in d["partitions"]:
        flat=[s for c in p["cells"] for s in c]
        if len(flat)!=len(set(flat)) or set(flat)!=set(feasible) or any(not c for c in p["cells"]):
            out.append(dict(id=p["id"],cell_best=None,worst_best=None));continue
        vals=[]
        for cell in p["cells"]:
            if any(k in p.get("unknown",[]) for k in cell):vals.append(None);continue
            vals.append(max(map(rate,set.intersection(*(feasible[k] for k in cell)))))
        out.append(dict(id=p["id"],cell_best=[str(v) if v is not None else None for v in vals],worst_best=str(min(vals)) if all(v is not None for v in vals) else None))
    return out
if __name__=="__main__":
    d=json.loads(P.read_text(encoding="utf-8"));r=analyze(d);assert r==d["expected"],r
    print(r)
