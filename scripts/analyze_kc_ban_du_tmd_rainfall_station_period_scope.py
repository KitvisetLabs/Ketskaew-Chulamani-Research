"""Original offline evidence fixture; no operational claim."""
import json
from pathlib import Path
from decimal import Decimal as D
def evaluate(r):
    total=sum(map(D,r["months"]))
    printed=D(r["printed_total"])
    normal=D(r["normal"]) if r["normal"] is not None else None
    return {"reported_month_sum":str(total),"total_matches":total==printed,"conditional_difference_from_legacy_normal":str(total-normal) if normal is not None else None,"full_calendar_year_confirmed":False,"actual_na_pho_rainfall":None,"site_water":None,"permission":None,"peace_effect":None}

def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "02-Design-and-Architecture/pre_feasibility/kc_ban_du_tmd_rainfall_station_period_scope_fixture.json").read_text(encoding="utf-8"))["cases"]
if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
