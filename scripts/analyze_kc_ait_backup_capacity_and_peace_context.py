"""Original offline evidence fixture; no operational claim."""
import json
from pathlib import Path
def evaluate(r):
    total=sum(r["monthly"])
    return {"total":total,"annual_conditional_days":round(r["tank"]/(total/r["days"]),3),"peak_conditional_days":round(r["tank"]/(r["peak"]/r["peak_days"]),3),"actual_coverage":None,"peace":None,"rights":"hold" if r["rights"] is False else "unknown" if r["rights"] is None else "review_only"}
def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "02-Design-and-Architecture/pre_feasibility/kc_ait_backup_capacity_and_peace_context_fixture.json").read_text(encoding="utf-8"))["cases"]
if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
