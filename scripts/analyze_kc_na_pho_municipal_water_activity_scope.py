"""Municipal historical documentary activity scope only."""
import json
from datetime import date
from pathlib import Path
def fixture():
    path=Path(__file__).resolve().parents[1]/"02-Design-and-Architecture/pre_feasibility/kc_na_pho_municipal_water_activity_scope_fixture.json"
    return json.loads(path.read_text(encoding="utf-8"))
def evaluate(f):
    rows=f["rows"]
    days=[(date.fromisoformat(b["date"])-date.fromisoformat(a["date"])).days for a,b in zip(rows,rows[1:])]
    return {"activity_records":len(rows),"distinct_activity_types":len({r["record_type"] for r in rows}),"documentary_date_gaps_days":days,"verified_asset_matches":0,"verified_dated_delivery":sum(r["actual_water_delivery_m3"] is not None for r in rows),"site_supply":None}
if __name__=="__main__":
    f=fixture()
    result=evaluate(f)
    assert result==f["expected"],result
    print(result)
