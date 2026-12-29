"""Original offline evidence fixture; no operational claim."""
import json
from pathlib import Path
from fractions import Fraction
from analyze_kc_awg_withdrawal_timing_boundary import cases as schedules,evaluate as storage
def evaluate(r):
    row=next(x for x in schedules() if x["id"]==r["timing"])
    incoming,served,overflow,closing=storage(row)
    if r["fraction"] is None:
        return [closing,served,None,None]
    f=Fraction(r["fraction"])
    if not 0<=f<=1:
        return [closing,served,None,None]
    usable=served*f
    cost=Fraction(r["paid"])/usable if usable>0 and type(r["paid"]) is int and r["paid"]>=0 else None
    return [closing,served,str(usable),str(cost) if cost is not None else None]

def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "02-Design-and-Architecture/pre_feasibility/kc_awg_accepted_delivery_boundary_fixture.json").read_text(encoding="utf-8"))["cases"]

if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
