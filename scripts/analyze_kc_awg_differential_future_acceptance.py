"""Original offline evidence fixture; no operational claim."""
import json
from pathlib import Path
from fractions import Fraction
from analyze_kc_awg_withdrawal_timing_boundary import cases as schedules,evaluate as storage
def evaluate(r):
    if r["daily"] is None or r["weekly"] is None:
        return None
    a,b=Fraction(r["daily"]),Fraction(r["weekly"])
    if not 0<=a<=1 or not 0<=b<=1:
        return None
    daily=storage(next(x for x in schedules() if x["id"]=="five_day_operating_draw"))[-1]
    weekly=storage(next(x for x in schedules() if x["id"]=="five_day_week_end"))[-1]
    x,y=daily*a,weekly*b
    return [str(x),str(y),str(x-y)]
def relative_threshold():
    return Fraction(2900,3220)

def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "02-Design-and-Architecture/pre_feasibility/kc_awg_differential_future_acceptance_fixture.json").read_text(encoding="utf-8"))["cases"]

if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
    assert str(relative_threshold())=="145/161"
