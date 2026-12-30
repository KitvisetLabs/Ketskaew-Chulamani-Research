"""Original offline evidence fixture; no operational claim."""
import json
from pathlib import Path
from decimal import Decimal as D
def evaluate(r):
    reports=r["reports"]
    lo=max(x["window_start"] for x in reports)
    hi=min(x["window_end"] for x in reports)
    keys={(x["day"],x["district"],x["mm"]) for x in reports}
    return {"intersection_days":max(hi-lo+1,0),"intersection":[lo,hi] if hi>=lo else None,"report_count":len(reports),"event_keys":len(keys),"naive_sum":str(sum(D(x["mm"]) for x in reports)),"event_depth":reports[0]["mm"] if len(keys)==1 else None,"actual_station_id":None,"actual_site_rain":None,"actual_site_flood":None,"permission":None,"peace_effect":None}

def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "02-Design-and-Architecture/pre_feasibility/kc_ban_du_na_pho_rain_event_window_intersection_fixture.json").read_text(encoding="utf-8"))["cases"]
if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
