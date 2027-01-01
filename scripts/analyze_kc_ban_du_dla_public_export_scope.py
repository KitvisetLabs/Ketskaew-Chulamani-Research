"""Original offline evidence fixture; no operational claim."""
import json
from pathlib import Path
def evaluate(row):
    volume=row["volume"]
    stock=volume if row["kind"]=="stock" and row["dated"] is not None else None
    return {"reported_volume":volume,"dated_stock":stock,"unique_asset":row["asset_id"] is not None,"actual_entitlement":None}

def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "02-Design-and-Architecture/pre_feasibility/kc_ban_du_dla_public_export_scope_fixture.json").read_text(encoding="utf-8"))["cases"]
if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
