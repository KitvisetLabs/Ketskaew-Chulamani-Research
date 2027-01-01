"""Original offline evidence fixture; no operational claim."""
import json
from pathlib import Path
from decimal import Decimal,ROUND_HALF_UP
def evaluate(r):
    ratio=(Decimal(r["disbursed"])*100/Decimal(r["allocation"])).quantize(Decimal("0.01"),rounding=ROUND_HALF_UP)
    return {"disbursement_pct":float(ratio),"allocation_minus_disbursement_thb":r["allocation"]-r["disbursed"],"reported_capacity_m3":r["capacity"],"reported_benefit_area_rai":r["area"],"reported_benefit_households":r["households"],"reported_complete":r["progress"]==100,"actual_water_stock":None,"owner_site_supply":None,"rights":None,"peace_efficacy":None}
def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "02-Design-and-Architecture/pre_feasibility/kc_ban_du_rid_lam_phang_chu_completed_report_scope_fixture.json").read_text(encoding="utf-8"))["cases"]
if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
