"""Original offline evidence fixture; no operational claim."""
import json
from pathlib import Path
from fractions import Fraction
from analyze_kc_awg_withdrawal_timing_boundary import cases as schedule_cases,evaluate as schedule
def evaluate(r):
    if r["rights"] is False or r["safety"] is False:
        return [None,None,"stop"]
    if r["rights"] is not True or r["safety"] is not True or r["daily"] is None or r["weekly"] is None:
        return [None,None,"hold"]
    a,b=map(Fraction,r["daily"])
    c,d=map(Fraction,r["weekly"])
    if not 0<=a<=b<=1 or not 0<=c<=d<=1:
        return [None,None,"hold"]
    rows=schedule_cases()
    daily=schedule(next(x for x in rows if x["id"]=="five_day_operating_draw"))[-1]
    weekly=schedule(next(x for x in rows if x["id"]=="five_day_week_end"))[-1]
    lo,hi=daily*a-weekly*d,daily*b-weekly*c
    mark="conditional_daily" if lo>0 else "conditional_weekly" if hi<0 else "indeterminate"
    return [str(lo),str(hi),mark]

def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "02-Design-and-Architecture/pre_feasibility/kc_awg_interval_robust_acceptance_fixture.json").read_text(encoding="utf-8"))["cases"]

if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
