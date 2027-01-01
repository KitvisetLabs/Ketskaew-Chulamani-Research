"""Original offline evidence fixture; no operational claim."""
import json
from pathlib import Path
def evaluate(r):
    return dict(seasonal_sum_match=r["wet"]+r["dry"]==r["annual"],dry_fraction=f'{r["dry"]}/{r["annual"]}' if r["annual"]>0 else None,actual_available_water=None,actual_hazard=None,rights=None,peace_effect=None,hold=True)
def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "02-Design-and-Architecture/pre_feasibility/kc_ban_du_historical_runoff_station_scope_fixture.json").read_text(encoding="utf-8"))["cases"]
if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
