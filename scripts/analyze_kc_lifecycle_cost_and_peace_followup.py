"""Original offline evidence fixture; no operational claim."""
import json
from pathlib import Path
def evaluate(r):
    pv=r["initial"]+r["maintenance_pv"]-r["savings_pv"]
    return {"dynamic_pv":pv,"delta_pv":pv-r["traditional"],"nominal_payback":round((r["initial"]-r["traditional"])/r["net_annual"],2),"nominal_remaining":round(r["remaining_years"]*r["net_annual"],2),"point_ratio_pct":round(100*r["late"]/r["early"],2),"actual_cost":None,"peace":None,"rights":"hold" if r["rights"] is False else "unknown" if r["rights"] is None else "review_only"}
def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "02-Design-and-Architecture/pre_feasibility/kc_lifecycle_cost_and_peace_followup_fixture.json").read_text(encoding="utf-8"))["cases"]
if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
