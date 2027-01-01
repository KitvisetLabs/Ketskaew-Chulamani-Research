"""Original offline evidence fixture; no operational claim."""
import json
from pathlib import Path
def evaluate(r):
    series=r["hourly_toy"]
    samples=[series[i] for i in r["sample_hours"]]
    return {"sample_count":len(samples),"sample_max":max(samples),"toy_full_max":max(series),"missed_peak":max(series)>max(samples),"actual_station_peak":None,"actual_supply":None,"permission":None,"peace_effect":None}

def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "02-Design-and-Architecture/pre_feasibility/kc_ban_du_station_sampling_peak_scope_fixture.json").read_text(encoding="utf-8"))["cases"]
if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
