"""Original offline evidence fixture; no operational claim."""
import json
from pathlib import Path
def evaluate(r):
    if r["kind"]=="air":
        return {"higher_ach":r["b_ach_lo"]>r["a_ach_hi"],"higher_peak":r["b_peak"]>r["a_peak"],"different_occupancy":r["a_occupancy"]!=r["b_occupancy"],"causal_rank":None,"approved":False}
    return {"activity_sample":r["liberia"]+r["ghana"],"endpoint_n":None,"harm_hold":r["reported_adverse"],"efficacy":False}
def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "02-Design-and-Architecture/pre_feasibility/kc_air_change_context_and_peace_adverse_fixture.json").read_text(encoding="utf-8"))["cases"]
if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
