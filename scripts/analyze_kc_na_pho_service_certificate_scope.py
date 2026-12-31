import json
from pathlib import Path
from fractions import Fraction

def load():
    p=Path(__file__).resolve().parents[1]/"02-Design-and-Architecture/pre_feasibility/kc_na_pho_service_certificate_scope_fixture.json"
    return json.loads(p.read_text(encoding="utf-8"))

def analyze(data):
    s=data["source"]
    count=len(s["rows"])
    local=sum(r["tambon"]=="Ban Du" for r in s["rows"])
    lo,hi=s["buriram_certificate_range"]
    return {"selected_rows":count,"selected_ban_du":local,"selected_share":Fraction(local,count),
            "province_range_count":hi-lo+1,"province_reported_count":s["buriram_passed_reported"],
            "actual_coverage":None,"actual_site_health_service":None}

if __name__=="__main__":
    print(analyze(load()))
