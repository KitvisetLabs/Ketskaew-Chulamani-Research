"""Original offline evidence fixture; no operational claim."""
import json
from pathlib import Path
def evaluate(r):
    return {"reported_capacity":r["cap"],"reported_stock":r["stock"],"known_transfer_year":r["year"] is not None,"handover_document_present":r["document"] is True,"stock_period_present":r["stockyear"] is not None,"reported_usable":r["status"],"actual_operator":None,"actual_site_supply":None,"rights":None,"peace_efficacy":None}
def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "02-Design-and-Architecture/pre_feasibility/kc_ban_du_dla_info_transfer_metadata_scope_fixture.json").read_text(encoding="utf-8"))["cases"]
if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
