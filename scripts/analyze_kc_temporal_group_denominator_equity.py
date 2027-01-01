import json
from fractions import Fraction
from pathlib import Path
P=Path(__file__).resolve().parents[1]/"02-Design-and-Architecture/pre_feasibility/kc_temporal_group_denominator_equity_fixture.json"
def analyze(d):
    results=[]
    for c in d["cases"]:
        rates=[];num=den=0;unknown=False
        for g in c["groups"]:
            if g is None:rates.append(None);continue
            a,b=g
            assert b>=0 and (a is None or 0<=a<=b)
            den+=b
            if a is None and b>0:unknown=True
            elif a is not None:num+=a
            rates.append(Fraction(a,b) if a is not None and b>0 else None)
        pooled=Fraction(num,den) if den and not unknown else None
        equal=sum(rates)/len(rates) if rates and all(x is not None for x in rates) else None
        results.append(dict(group=[str(x) if x is not None else None for x in rates],pooled=str(pooled) if pooled is not None else None,equal_group=str(equal) if equal is not None else None))
    return results
if __name__=="__main__":
    d=json.loads(P.read_text(encoding="utf-8"));r=analyze(d);assert r==d["expected"],r
    print(r)
