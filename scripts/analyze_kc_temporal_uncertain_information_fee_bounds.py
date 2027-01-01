import json,itertools,copy
from fractions import Fraction
from pathlib import Path
P=Path(__file__).resolve().parents[1]/"02-Design-and-Architecture/pre_feasibility/kc_temporal_uncertain_information_fee_bounds_fixture.json"
def analyze(d):
    gs=[set(g) for g in d["groups"]];slots=sorted(set.union(*gs));alloc=[frozenset(z) for k in range(len(slots)+1) for z in itertools.combinations(slots,k)]
    def rate(z):return min(Fraction(len(z&g),len(g)) for g in gs)
    out=[]
    for c in d["cases"]:
        if c["d_completions"] is None:
            out.append(dict(id=c["id"],bounds={k:None for k in d["partitions"]},robust={k:None for k in d["partitions"]}));continue
        vals={k:[] for k in d["partitions"]}
        for fee in range(c["fee_range"][0],c["fee_range"][1]+1):
            for avail in c["d_completions"]:
                states=copy.deepcopy(d["base_states"]);states["D"]["available"]=avail
                feasible={k:{z for z in alloc if z<=set(s["available"]) and sum(cost*len(z&g) for cost,g in zip(s["costs"],gs))<=d["budget"]-fee} for k,s in states.items()}
                for key,cells in d["partitions"].items():
                    vals[key].append(min(max(map(rate,set.intersection(*(feasible[k] for k in cell)))) for cell in cells))
        out.append(dict(id=c["id"],bounds={k:[str(min(v)),str(max(v))] for k,v in vals.items()},robust={k:str(min(v)) for k,v in vals.items()}))
    return out
if __name__=="__main__":
    d=json.loads(P.read_text(encoding="utf-8"));r=analyze(d);assert r==d["expected"],r
    print(r)
