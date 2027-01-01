"""Original offline evidence fixture; no operational claim."""
import json
from pathlib import Path
def evaluate(r):
    d=r["eui_base"]-r["eui_new"]
    ann=d*r["area"]
    cool=r["cooling_baseline"]-r["cooling_new"]
    return {"eui_delta":round(d,2),"eui_pct":round(100*d/r["eui_base"],2),"annual_room_kwh":round(ann,2),"monthly_cooling_delta":round(cool,2),"conditional_ratio":round(12*cool/ann,2),"actual_energy":None,"peace":None,"rights":"hold" if r["rights"] is False else "unknown" if r["rights"] is None else "review_only"}
def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "02-Design-and-Architecture/pre_feasibility/kc_dynamic_window_denominator_and_peace_behavior_fixture.json").read_text(encoding="utf-8"))["cases"]
if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
