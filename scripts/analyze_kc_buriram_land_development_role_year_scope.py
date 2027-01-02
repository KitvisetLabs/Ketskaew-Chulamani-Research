"""Historical land-development planned activity roles (not rights or site supply)."""
import json,hashlib
from pathlib import Path
from fractions import Fraction
ROOT=Path(__file__).resolve().parents[1]
def result():
    f=json.loads((ROOT/"02-Design-and-Architecture/pre_feasibility/kc_buriram_land_development_role_year_scope_fixture.json").read_text())
    raw=(ROOT/f["prior_path"]).read_bytes()
    assert hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\0"+raw).hexdigest()==f["prior_blob"]
    years={}; basic={}; strategic={}; other={}; pond={}; agri={}
    for r in f["rows"]:
        y=str(r["fy"]); v=r["budget_thb"]
        years[y]=years.get(y,0)+v
        for d,matched in [(basic,r["category"]=="basic"),(strategic,r["category"]=="strategic-agriculture"),(other,r["category"]=="strategic-social"),(pond,r["role"]=="pond"),(agri,r["role"]=="Agri-Map")]:
            d[y]=d.get(y,0)+(v if matched else 0)
    return dict(rows=len(f["rows"]),year_totals=years,year_basic=basic,year_strategic_agriculture=strategic,year_other_strategic=other,year_pond=pond,year_agri_map=agri,pond_ratio_66_65=str(Fraction(pond["66"],pond["65"])))
if __name__=="__main__": print(json.dumps(result(),sort_keys=True))
