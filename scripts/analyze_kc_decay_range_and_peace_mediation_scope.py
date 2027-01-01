"""Original offline evidence fixture; no operational claim."""
import json
from pathlib import Path
def evaluate(r):
    if r["kind"]=="physical":
        a,b=r["co2"],r["pm"]
        return {"overlap":[max(a[0],b[0]),min(a[1],b[1])],"co2_rate":[round(60/a[1],2),round(60/a[0],2)],"pm_apparent_rate":[round(60/b[1],2),round(60/b[0],2)],"equal_or_paired":False,"actual_site":None,"approved":False}
    delta=r["treatment_pct"]-r["comparison_pct"]
    return {"sites":r["treatment_sites"]+r["comparison_sites"],"difference_pp":delta,"relative_pct":round(100*delta/r["comparison_pct"],2),"actual_incident_count":None,"trust_improvement_verified":False,"kc_efficacy":False}
def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "02-Design-and-Architecture/pre_feasibility/kc_decay_range_and_peace_mediation_scope_fixture.json").read_text(encoding="utf-8"))["cases"]
if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
