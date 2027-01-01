"""Original offline evidence fixture; no operational claim."""
import json
from pathlib import Path
def evaluate(r):
    if r["kind"]=="table":
        total=round(sum(r["bins"]),2)
        return {"sum":total,"rounding_compatible":abs(total-r["reported"])<=len(r["bins"])*0.05+0.05,"scope_reconciled":False,"approved":False}
    if r["kind"]=="energy":
        direct=round(r["generation"]-r["direct"],2)
        combined=round(r["generation"]-r["combined"],2)
        return {"direct_net":direct,"combined_net":combined,"reported_matches":r["reported"] in (direct,combined),"site":None,"approved":False}
    if r["kind"]=="time":
        return {"annual_positive":r["annual_generation"]>r["annual_load"],"bin_deficit":r["bin_net"]<0,"storage_size":None,"approved":False}
    return {"cohort_reconciles":sum(r[k] for k in ("direct","nonparticipant","control"))==r["total"],"direct_pct":round(100*r["direct"]/r["total"],2),"causal_participation":False,"efficacy":False}
def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "02-Design-and-Architecture/pre_feasibility/kc_pv_time_balance_and_peace_scope_fixture.json").read_text(encoding="utf-8"))["cases"]
if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
