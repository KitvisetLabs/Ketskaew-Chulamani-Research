"""Original offline evidence fixture; no operational claim."""
import json
from pathlib import Path
def evaluate(r):
    return dict(synthetic_discharge_record=r["match"] is True and r["kind"]=="discharge" and r["value"] is True,actual_current_station_discharge=None,actual_site_water=None,rights=None,peace_effect=None,hold=True)
def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "02-Design-and-Architecture/pre_feasibility/kc_ban_du_station_measurement_type_scope_fixture.json").read_text(encoding="utf-8"))["cases"]
if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
