"""Original offline evidence fixture; no operational claim."""
import json
from pathlib import Path
def evaluate(r):
    if r["initial"]!=0 or r["duty"] not in (5,7) or r["draw"] not in ("end","daily") or (r["draw"]=="daily" and r["duty"]!=5):
        return None
    stored=inflow=served=overflow=0
    for day in range(14):
        op=day%7<r["duty"]
        new=520 if op else 0
        inflow+=new
        stored+=new
        spill=max(0,stored-3300)
        overflow+=spill
        stored-=spill
        demand=400 if r["draw"]=="end" and day%7==6 else 80 if r["draw"]=="daily" and op else 0
        draw=min(stored,demand)
        served+=draw
        stored-=draw
    assert inflow==stored+served+overflow
    return [inflow,served,overflow,stored]

def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "02-Design-and-Architecture/pre_feasibility/kc_awg_withdrawal_timing_boundary_fixture.json").read_text(encoding="utf-8"))["cases"]

if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
