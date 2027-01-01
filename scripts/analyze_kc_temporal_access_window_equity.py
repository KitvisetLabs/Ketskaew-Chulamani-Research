import json
from fractions import Fraction
from pathlib import Path
P=Path(__file__).resolve().parents[1]/"02-Design-and-Architecture/pre_feasibility/kc_temporal_access_window_equity_fixture.json"
def analyze(d):
    out=[];n=sum(len(w) for w in d["groups"].values())
    for s in d["scenarios"]:
        counts=[];lo=hi=0
        for g,windows in d["groups"].items():
            known=unknown=0
            for t in windows:
                if t not in s["open"]:continue
                if [g,t] in s["unknown_route"]:unknown+=1
                else:known+=1
            counts.append(None if unknown else known);lo+=known;hi+=known+unknown
        out.append(dict(counts=counts,pooled=str(Fraction(lo,n)) if lo==hi else None,bounds=[str(Fraction(lo,n)),str(Fraction(hi,n))]))
    return out
if __name__=="__main__":
    d=json.loads(P.read_text(encoding="utf-8"));r=analyze(d)
    assert r==d["expected"],r
    print(r)
