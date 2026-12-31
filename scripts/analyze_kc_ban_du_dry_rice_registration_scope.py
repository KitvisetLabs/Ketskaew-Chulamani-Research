"""Dry-season rice reported crop area, not actual irrigation."""
import json
from decimal import Decimal
from pathlib import Path

def fixture():
    path=Path(__file__).resolve().parents[1]/"02-Design-and-Architecture/pre_feasibility/kc_ban_du_dry_rice_registration_scope_fixture.json"
    return json.loads(path.read_text(encoding="utf-8"))
def evaluate(f):
    a,b=f["rows"]
    def area(r): return Decimal(r["ban_du_rai"])
    return {"ban_du_change_rai":str(area(b)-area(a)),"district_share_pct":[round(float(area(r)/Decimal(r["district_rai"])*100),4) for r in (a,b)],"displayed_moo_sums_match":[sum(Decimal(x) for x in r["moo_area_rai"].values())==area(r) for r in (a,b)],"conditional_1mm_l":[int(area(r)*1600) for r in (a,b)],"moo6_record_absent":all("06" not in r["moo_area_rai"] for r in (a,b)),"actual_irrigation":None}
if __name__=="__main__":
    f=fixture()
    result=evaluate(f)
    assert result==f["expected"],result
    print(result)
