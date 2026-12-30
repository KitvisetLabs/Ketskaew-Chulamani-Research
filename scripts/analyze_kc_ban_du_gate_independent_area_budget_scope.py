"""Original offline evidence fixture; no operational claim."""
import json
from pathlib import Path
def evaluate(r):
    a,b=r["irrigation"],r["service"]
    return {"reported_irrigation_rai":a,"reported_agricultural_service_rai":b,"reported_storage_area_rai":r["footprint"],"unmatched_area_difference_rai":b-a if a is not None and b is not None else None,"planned_repair_thb":r["budget"],"location_conflict":r["location"]=="conflict","current_water_stock":None,"actual_spend":None,"site_supply":None,"rights":None,"peace_efficacy":None}
def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "02-Design-and-Architecture/pre_feasibility/kc_ban_du_gate_independent_area_budget_scope_fixture.json").read_text(encoding="utf-8"))["cases"]
if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
