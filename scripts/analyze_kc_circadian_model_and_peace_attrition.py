"""Original offline evidence fixture; no operational claim."""
import json
from pathlib import Path
def evaluate(r):
    return {"delta_sda_pp":round(r["sda_high"]-r["sda_low"],2),"modeled_energy_units":round(100-r["energy_reduction"],2),"wave3_pct":round(100*r["wave3"]/r["analysis_n"],2),"causal_estimate":None,"actual_energy":None,"rights":"hold" if r["rights"] is False else "unknown" if r["rights"] is None else "review_only"}
def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "02-Design-and-Architecture/pre_feasibility/kc_circadian_model_and_peace_attrition_fixture.json").read_text(encoding="utf-8"))["cases"]
if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
