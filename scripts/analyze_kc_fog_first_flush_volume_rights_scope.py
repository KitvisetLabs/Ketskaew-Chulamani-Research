"""Original offline evidence fixture; no operational claim."""
import json
from pathlib import Path
def evaluate(r):
    valid=r["matched"] is True and r["rights"] is True and 0<=r["passing"]<=100
    return {"conditional_screened_volume":r["passing"] if valid else None,"actual_qualified":None,"actual_kc_supply":None}

def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "02-Design-and-Architecture/pre_feasibility/kc_fog_first_flush_volume_rights_scope_fixture.json").read_text(encoding="utf-8"))["cases"]
if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
