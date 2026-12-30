"""Original offline evidence fixture; no operational claim."""
import json
from pathlib import Path
from fractions import Fraction
def evaluate(r):
    start,end=r["listed_start"],r["study_end"]
    years=end-start+1
    return {"conditional_max_year_count":years,"meets_30_year_bound_if_literal":years>=30,"selected_fraction":str(Fraction(30,152)),"actual_station_selected":None,"actual_station_series":None,"actual_site_rainfall":None,"peace_effect":None}

def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "02-Design-and-Architecture/pre_feasibility/kc_ban_du_tmd_historical_station_selection_scope_fixture.json").read_text(encoding="utf-8"))["cases"]
if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
