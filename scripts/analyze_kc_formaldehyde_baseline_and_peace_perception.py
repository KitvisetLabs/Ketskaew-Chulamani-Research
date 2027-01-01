"""Original offline evidence fixture; no operational claim."""
import json
from pathlib import Path
def evaluate(r):
    d,p=r["drop"],r["pct"]
    b=d/(p/100) if d is not None and p else None
    return dict(baseline=round(b,3) if b is not None else None,residual=round(b-d,3) if b is not None else None,actual=None)
def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "02-Design-and-Architecture/pre_feasibility/kc_formaldehyde_baseline_and_peace_perception_fixture.json").read_text(encoding="utf-8"))["cases"]
if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
