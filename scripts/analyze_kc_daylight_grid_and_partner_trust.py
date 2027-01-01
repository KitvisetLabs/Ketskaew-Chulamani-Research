"""Original offline evidence fixture; no operational claim."""
import json
from pathlib import Path
def evaluate(r):
    return {"coarse_pp":round(100/r["coarse"],3),"fine_pp":round(100/r["fine"],3),"coarse_fraction_pct":round(100*r["accepted_coarse"]/r["total"],2),"rechecked_fraction_pct":round(100*r["accepted_rechecked"]/r["total"],2),"actual_glare":None,"peace":None,"rights":"hold" if r["rights"] is False else "unknown" if r["rights"] is None else "review_only"}
def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "02-Design-and-Architecture/pre_feasibility/kc_daylight_grid_and_partner_trust_fixture.json").read_text(encoding="utf-8"))["cases"]
if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
