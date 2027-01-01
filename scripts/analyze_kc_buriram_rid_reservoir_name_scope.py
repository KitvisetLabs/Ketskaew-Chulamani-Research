"""Indexed historical reservoir arithmetic only."""
import json
from decimal import Decimal
from pathlib import Path
def fixture():
    path=Path(__file__).resolve().parents[1]/"02-Design-and-Architecture/pre_feasibility/kc_buriram_rid_reservoir_name_scope_fixture.json"
    return json.loads(path.read_text(encoding="utf-8"))
def evaluate(f):
    a,b=f["indexed_row168"],f["plan_row252"]
    return {"computed_usable_million_m3":str(Decimal(a["current_stock_million_m3"])-Decimal(a["minimum_million_m3"])),"same_capacity":a["capacity_million_m3"]==b["capacity_million_m3"],"same_minimum":a["minimum_million_m3"]==b["minimum_million_m3"],"same_name":a["name_th"]==b["name_th"],"conditional_daily_release_l":int(Decimal(a["daily_release_million_m3"])*1000000000),"asset_identity":None,"site_delivery":None}
if __name__=="__main__":
    f=fixture()
    result=evaluate(f)
    assert result==f["expected"],result
    print(result)
