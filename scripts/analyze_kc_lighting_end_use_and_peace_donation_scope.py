"""Original offline evidence fixture; no operational claim."""
import json
from pathlib import Path
def evaluate(r):
    share=r["lighting_share"]
    return {"conditional_low_pct":round(100*share*r["low"],2) if share is not None else None,"conditional_high_pct":round(100*share*r["high"],2) if share is not None else None,"actual_total":None,"causal_peace":None,"rights":"hold" if r["rights"] is False else "unknown" if r["rights"] is None else "review_only"}
def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "02-Design-and-Architecture/pre_feasibility/kc_lighting_end_use_and_peace_donation_scope_fixture.json").read_text(encoding="utf-8"))["cases"]
if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
