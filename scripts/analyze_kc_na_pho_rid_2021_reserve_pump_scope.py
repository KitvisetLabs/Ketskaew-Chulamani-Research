"""Original offline evidence fixture; no operational claim."""
import json
from pathlib import Path
def evaluate(row):
    return {"share":round(100*row["usable"]/row["volume"],2),"accepted_local_delivery":row["delivery"]}

def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "02-Design-and-Architecture/pre_feasibility/kc_na_pho_rid_2021_reserve_pump_scope_fixture.json").read_text(encoding="utf-8"))["cases"]
if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
