"""Original offline evidence fixture; no operational claim."""
import json
from pathlib import Path
def evaluate(r):
    gap=r["monthly_pwa"]-r["pwa"]
    return {"gap":gap,"inlet_pct":round(100*r["inlet"]/r["pwa"],2) if gap==0 else None,"outlet_inlet_pct":round(100*r["outlet"]/r["inlet"],2),"outlet_pwa_pct":round(100*r["outlet"]/r["pwa"],2) if gap==0 else None,"accepted_reuse":None,"peace":None,"rights":"hold" if r["rights"] is False else "unknown" if r["rights"] is None else "review_only"}
def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "02-Design-and-Architecture/pre_feasibility/kc_ait_outlet_and_peace_acknowledgment_fixture.json").read_text(encoding="utf-8"))["cases"]
if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
