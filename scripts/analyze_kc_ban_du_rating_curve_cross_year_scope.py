"""Original offline evidence fixture; no operational claim."""
import json
from pathlib import Path
from decimal import Decimal
def evaluate(r):
    small=Decimal(str(r["area_km2"]))<=1500
    # Conservative evidence gate, not a rating-curve method or engineering approval.
    eligible=(r["station_match"] is True and r["trend_aligned"] is True and r["cross_section_known"] is True and r["range_covered"] is True and not (small and r["cross_section_changed"] is not False))
    return {"small_catchment_class":small,"historical_points_reviewable":eligible,"current_discharge":None,"actual_site_supply":None,"permission":None,"peace_effect":None}

def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "02-Design-and-Architecture/pre_feasibility/kc_ban_du_rating_curve_cross_year_scope_fixture.json").read_text(encoding="utf-8"))["cases"]
if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
