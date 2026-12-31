"""Dry season project plan arithmetic; no physical delivery or use claim."""
import json
from pathlib import Path
def fixture():
    path=Path(__file__).resolve().parents[1]/"02-Design-and-Architecture/pre_feasibility/kc_buriram_rid_project_allocation_scope_fixture.json"
    return json.loads(path.read_text(encoding="utf-8"))
def evaluate(f):
    rows=f["rows"]
    return {"mixed_forecast_m3_per_rai":[round(r["agri_water_million_m3"]*1e6/r["forecast_total_rai"],4) for r in rows],"rice_only_mismatched_proxy":[round(r["agri_water_million_m3"]*1e6/r["rice_rai"],4) for r in rows],"forecast_sum_matches":[r["rice_rai"]+r["field_crop_rai"]==r["forecast_total_rai"] for r in rows],"actual_demand":None,"site_coverage":None}
if __name__=="__main__":
    f=fixture()
    result=evaluate(f)
    assert result==f["expected"],result
    print(result)
