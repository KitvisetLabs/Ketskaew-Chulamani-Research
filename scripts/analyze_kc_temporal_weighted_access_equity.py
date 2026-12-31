import json
from fractions import Fraction
from pathlib import Path
P=Path(__file__).resolve().parents[1]/"02-Design-and-Architecture/pre_feasibility/kc_temporal_weighted_access_equity_fixture.json"
def analyze(d):
    out=[];den=sum(sum(g.values()) for g in d["groups"].values());n=sum(len(g) for g in d["groups"].values())
    for s in d["scenarios"]:
        group=[];lo=hi=0;count=0
        for g in d["groups"].values():
            known=unknown=0
            for t,w in g.items():
                t=int(t)
                if t in s["closed_route"] or (t not in s["open"] and t not in s["unknown_open"]):continue
                if t in s["unknown_open"] or t in s["unknown_route"]:unknown+=w
                else:known+=w;count+=1
            group.append(None if unknown else str(Fraction(known,sum(g.values()))))
            lo+=known;hi+=known+unknown
        out.append(dict(group=group,pooled=str(Fraction(lo,den)) if lo==hi else None,bounds=[str(Fraction(lo,den)),str(Fraction(hi,den))],unweighted=str(Fraction(count,n)) if lo==hi else None))
    return out
if __name__=="__main__":
    d=json.loads(P.read_text(encoding="utf-8"));r=analyze(d);assert r==d["expected"],r
    print(r)
