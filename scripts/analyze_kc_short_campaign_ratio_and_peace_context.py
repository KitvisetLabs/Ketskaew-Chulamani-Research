"""Original offline evidence fixture; no operational claim."""
import json
from pathlib import Path
def evaluate(r):
    indoor,outdoor=r["indoor"],r["outdoor"]
    high,n=r["site_high"],r["sites"]
    return dict(ratio=round(indoor/outdoor,2) if outdoor and indoor is not None else None,site_high_percent=round(100*high/n,2) if n and high is not None else None,annual=None,site=None)
def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "02-Design-and-Architecture/pre_feasibility/kc_short_campaign_ratio_and_peace_context_fixture.json").read_text(encoding="utf-8"))["cases"]
if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
