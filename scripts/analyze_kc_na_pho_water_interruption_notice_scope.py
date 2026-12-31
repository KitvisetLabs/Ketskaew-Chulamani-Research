import json
from pathlib import Path
from datetime import date,datetime,timedelta,timezone

def load():
    p=Path(__file__).resolve().parents[1]/"02-Design-and-Architecture/pre_feasibility/kc_na_pho_water_interruption_notice_scope_fixture.json"
    return json.loads(p.read_text(encoding="utf-8"))

def analyze(data):
    a,b,c=data["sources"]
    gap=(date.fromisoformat(b["date"])-date.fromisoformat(a["date"])).days
    start=datetime.fromisoformat(c["start"])
    # All-day planned window ends at next midnight by convention, not an actual restart.
    end=datetime.combine(date.fromisoformat(c["planned_through"])+timedelta(days=1),datetime.min.time(),tzinfo=timezone(timedelta(hours=7)))
    return {"date_gap_days":gap,"planned_window_hours":(end-start).total_seconds()/3600,
            "actual_duration":None,"actual_site_supply":None}

if __name__=="__main__":
    print(analyze(load()))
