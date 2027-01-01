"""Original offline evidence fixture; no operational claim."""
import json
from pathlib import Path
def evaluate(r):
    return {"named_record":r["named"],"documentary_transfer_match":r["accept"],"maintenance_record":r["om"],"quality_record":r["quality"],"all_document_classes":r["accept"] and r["om"] and r["quality"],"current_operator":None,"site_supply":None,"rights":None,"peace_efficacy":None}
def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "02-Design-and-Architecture/pre_feasibility/kc_ban_du_small_project_transfer_monitoring_scope_fixture.json").read_text(encoding="utf-8"))["cases"]
if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
