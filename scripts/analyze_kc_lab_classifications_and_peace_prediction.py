"""Original offline evidence fixture; no operational claim."""
import json
from pathlib import Path
def evaluate(r):
    if r["kind"]=="physical":
        return {"reconciles":r["suitable"]+r["insufficient"]+r["unsuitable"]==r["total"],"non_suitable_pct":round(100*(r["insufficient"]+r["unsuitable"])/r["total"],2),"infection_rate":None,"approved":False}
    return {"positive_mean_interval":r["ci"][0]>0,"prediction_spans_zero":r["pi"][0]<=0<=r["pi"][1],"guaranteed_benefit":False,"kc_efficacy":False}
def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "02-Design-and-Architecture/pre_feasibility/kc_lab_classifications_and_peace_prediction_fixture.json").read_text(encoding="utf-8"))["cases"]
if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
