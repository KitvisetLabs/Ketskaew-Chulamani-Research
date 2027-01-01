"""Original offline evidence fixture; no operational claim."""
import json
from pathlib import Path
def evaluate(r):
    return {"cumulative_listed":r["target"] in r["cumulative_provinces"],"current_listed":r["target"] in r["current_provinces"],"current_list_count":len(r["current_provinces"]),"actual_site_flood":None,"district_flood":None,"actual_site_rain":None,"site_permission":None,"peace_effect":None}

def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "02-Design-and-Architecture/pre_feasibility/kc_ban_du_rain_disaster_reporting_scope_fixture.json").read_text(encoding="utf-8"))["cases"]
if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
