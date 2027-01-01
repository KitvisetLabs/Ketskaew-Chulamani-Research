import json
from fractions import Fraction
from pathlib import Path

def load():
    p=Path(__file__).resolve().parents[1]/"02-Design-and-Architecture/pre_feasibility/kc_na_pho_capacity_unit_conflict_fixture.json"
    return json.loads(p.read_text(encoding="utf-8"))

def analyze(data):
    s=data["source"]
    d,m,t,days=s["reported_daily_m3"],s["reported_monthly_m3"],Fraction(s["reported_tower_liters"],1000),data["conditional_days"]
    return {"daily_times_days":d*days,"month_conflict_ratio":Fraction(d*days,m),
            "tower_hours_daily_proxy":t*24/d,"tower_hours_monthly_proxy":t*24/(Fraction(m,days)),
            "accepted_site_supply":None,"accepted_quality":None}

if __name__=="__main__":
    print(analyze(load()))
