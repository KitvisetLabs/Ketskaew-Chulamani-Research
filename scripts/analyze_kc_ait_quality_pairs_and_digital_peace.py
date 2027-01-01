"""Original offline evidence fixture; no operational claim."""
import json
from pathlib import Path
def evaluate(r):
    x,y=r["inlet"],r["outlet"]
    pct=round(100*(x-y)/x,2) if x is not None and x>0 and y is not None else None
    return {"bod_pct":pct,"accepted_use":None,"peace":None,"rights":"hold" if r["rights"] is False else "unknown" if r["rights"] is None else "review_only"}
def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "02-Design-and-Architecture/pre_feasibility/kc_ait_quality_pairs_and_digital_peace_fixture.json").read_text(encoding="utf-8"))["cases"]
if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
