"""Original offline evidence fixture; no operational claim."""
import json
from pathlib import Path
from decimal import Decimal as D
def evaluate(r):
    records=r["records"]
    keys={(x["date"],x["district"],x["quantity_mm"]) for x in records}
    mm=D(records[0]["quantity_mm"])
    return {"report_count":len(records),"distinct_reported_event_keys":len(keys),"naive_sum_mm":str(sum(D(x["quantity_mm"]) for x in records)),"one_reported_depth_mm":str(mm) if len(keys)==1 else None,"exceeds_very_heavy_threshold":mm>D("90.0"),"actual_site_rainfall":None,"design_intensity":None,"return_period":None,"actual_site_flood":None,"permission":None,"peace_effect":None}

def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "02-Design-and-Architecture/pre_feasibility/kc_ban_du_na_pho_reported_rain_event_scope_fixture.json").read_text(encoding="utf-8"))["cases"]
if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
