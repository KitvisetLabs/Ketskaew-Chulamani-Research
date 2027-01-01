import json
from fractions import Fraction
from pathlib import Path
P=Path(__file__).resolve().parents[1]/"02-Design-and-Architecture/pre_feasibility/kc_temporal_missing_denominator_bounds_fixture.json"
def analyze(d):
    a=d["known_group"]["covered"];b=d["known_group"]["total"];out=[]
    for c in d["cases"]:
        if c["den_range"] is None:
            out.append(dict(pooled=None,bounds=None,equal_group=None));continue
        low,high=c["den_range"];covered=c["covered"]
        assert 0<=low<=high
        possible=[]
        for den in range(low,high+1):
            for num in range(den+1) if covered is None else [covered]:
                assert 0<=num<=den
                possible.append(Fraction(a+num,b+den))
        lo=min(possible);hi=max(possible)
        eq=(Fraction(a,b)+Fraction(covered,low))/2 if low==high and low>0 and covered is not None else None
        out.append(dict(pooled=str(lo) if lo==hi else None,bounds=[str(lo),str(hi)],equal_group=str(eq) if eq is not None else None))
    return out
if __name__=="__main__":
    d=json.loads(P.read_text(encoding="utf-8"));r=analyze(d);assert r==d["expected"],r
    print(r)
