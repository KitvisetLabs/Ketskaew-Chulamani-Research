"""Original offline evidence fixture; no operational claim."""
import json
from pathlib import Path
def evaluate(r):
    percent=round(100*(1-r["current"]/r["baseline"]),2)
    return [percent,None if r["pipe"] is None else round(r["pipe"]-percent,2)]
def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "02-Design-and-Architecture/pre_feasibility/kc_kmutt_water_consumption_metric_scope_fixture.json").read_text(encoding="utf-8"))["cases"]
if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
