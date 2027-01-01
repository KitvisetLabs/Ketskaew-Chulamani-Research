"""Original offline evidence fixture; no operational claim."""
import json
from pathlib import Path
def evaluate(r):
    rows=r["items"]
    known=[x["capacity"] for x in rows if x["capacity"] is not None]
    return {"named_rows":len(rows),"known_capacity_rows":len(known),"known_capacity_partial_sum":sum(known),"missing_capacity_rows":len(rows)-len(known),"actual_assets":None,"current_stock":None,"owner_site_supply":None,"rights":None,"peace_efficacy":None}
def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "02-Design-and-Architecture/pre_feasibility/kc_ban_du_hii_small_project_registry_scope_fixture.json").read_text(encoding="utf-8"))["cases"]
if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
