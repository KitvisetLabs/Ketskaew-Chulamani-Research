"""Original offline evidence fixture; no operational claim."""
import json
from pathlib import Path
def evaluate(r):
    return {"registry_record":r["kind"]=="gate_inventory","completion_report":r["kind"]=="storage_work","nominal_capacity_million_m3":r["raw"],"current_storage":None,"linked_asset_id":None,"site_water":None,"rights":None,"peace_efficacy":None}
def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "02-Design-and-Architecture/pre_feasibility/kc_ban_du_gate_inventory_vs_storage_work_scope_fixture.json").read_text(encoding="utf-8"))["cases"]
if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
