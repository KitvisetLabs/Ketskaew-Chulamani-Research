"""Original offline evidence fixture; no operational claim."""
import json
from pathlib import Path
def evaluate(r):
    return {"normalized_model_lighting":100-r["saving"],"light_rrmse":r["light_error"],"heat_rrmse":r["heat_error"],"delayed_pct":round(100*r["delayed"]/r["initial"],2),"actual_savings":None,"peace":None,"rights":"hold" if r["rights"] is False else "unknown" if r["rights"] is None else "review_only"}
def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "02-Design-and-Architecture/pre_feasibility/kc_existing_daylight_validation_and_peace_durability_fixture.json").read_text(encoding="utf-8"))["cases"]
if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
