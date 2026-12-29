"""Original offline evidence fixture, no live operation."""
import json
from pathlib import Path
from fractions import Fraction
def evaluate(r):
    c,d=r["cfads"],r["debt"]
    if len(c)!=len(d) or not c or any(type(v) is not int for v in c+d) or any(v<=0 for v in d):
        return ["stop" if r["safety"] is False or r["peace"] is False else "hold",None,None]
    annual=Fraction(sum(c),sum(d))
    worst=min(Fraction(a,b) for a,b in zip(c,d))
    result="review_only"
    if r["safety"] is False or r["peace"] is False:
        result="stop"
    elif any(r[x] is not True for x in ("site","safety","peace","signed")) or worst<Fraction(13,10):
        result="hold"
    return [result,str(annual),str(worst)]

def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "02-Design-and-Architecture/pre_feasibility/lm002_c15_phase_cash_gate_fixture.json").read_text(encoding="utf-8"))["cases"]

if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
