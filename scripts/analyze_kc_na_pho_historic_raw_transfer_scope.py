"""Original offline evidence fixture; no operational claim."""
import json
from pathlib import Path
def evaluate(r):
    historical=r["kind"]=="raw_water" and r["stage"]=="implementation_activity" and r["area"]=="Na Pho municipality"
    return {"historical_raw_transfer_report":historical,"commissioned_capacity":None,"delivered_potable_volume":None,"owner_site_available":None,"peace_efficacy":None}
def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "02-Design-and-Architecture/pre_feasibility/kc_na_pho_historic_raw_transfer_scope_fixture.json").read_text(encoding="utf-8"))["cases"]
if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
