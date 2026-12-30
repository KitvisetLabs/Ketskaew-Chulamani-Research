"""Original offline evidence fixture; no operational claim."""
import json
from pathlib import Path
def evaluate(r):
    if r["kind"]=="air":
        ach=r["ach"]
        return {"intervention_pct":round(100*r["intervened"]/r["monitored"],2),"time_constant_h":round(1/ach,2) if ach is not None and ach>0 else None,"clearance_verified":False,"site":None,"approved":False}
    attended=r["invited"]-r["declined"]-r["never_attended"]
    return {"assigned_reconciles":r["invited"]+r["control"]==r["total"],"any_attendance":attended,"attendance_pct":round(100*attended/r["invited"],2),"completed":None,"kc_efficacy":False}
def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "02-Design-and-Architecture/pre_feasibility/kc_iaq_scope_and_peace_attendance_fixture.json").read_text(encoding="utf-8"))["cases"]
if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
