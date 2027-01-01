"""Annual snapshot table crosswalk only."""
import json
from decimal import Decimal
from pathlib import Path
def fixture():
    path=Path(__file__).resolve().parents[1]/"02-Design-and-Architecture/pre_feasibility/kc_buriram_rid_annual_snapshot_continuity_fixture.json"
    return json.loads(path.read_text(encoding="utf-8"))
def evaluate(f):
    rows=f["rows"]
    def usable(r): return Decimal(r["stock"])-Decimal(r["minimum"])
    return {"adjacent_exact_value_matches":sum(a["stock"]==b["prior_stock"] for a,b in zip(rows,rows[1:])),"adjacent_exact_name_matches":sum(a["name_th"]==b["name_th"] for a,b in zip(rows,rows[1:])),"conditional_usable":[format(usable(r),".3f") for r in rows],"reported_usable_numeric_match":[usable(r)==Decimal(r["reported_usable"]) for r in rows],"asset_identity":None,"site_delivery":None}
if __name__=="__main__":
    f=fixture()
    result=evaluate(f)
    assert result==f["expected"],result
    print(result)
