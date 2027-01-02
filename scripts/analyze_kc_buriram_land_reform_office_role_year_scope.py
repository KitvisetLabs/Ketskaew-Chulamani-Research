"""Historical administrative role/year budget, no property title inference."""
import json, hashlib
from pathlib import Path
from fractions import Fraction
ROOT=Path(__file__).resolve().parents[1]
def result():
    f=json.loads((ROOT/"02-Design-and-Architecture/pre_feasibility/kc_buriram_land_reform_office_role_year_scope_fixture.json").read_text())
    prior=(ROOT/f["prior_path"]).read_bytes()
    assert hashlib.sha1(b"blob "+str(len(prior)).encode()+b"\0"+prior).hexdigest()==f["prior_blob"]
    rows=f["rows"]; categories={}; units={}
    for r in rows:
        y=str(r["fy"]); cat=r["category"]
        z=categories.setdefault(y,{}); z[cat]=z.get(cat,0)+r["budget_thb"]
        u=units.setdefault(y,{}); u[r["unit"]]=u.get(r["unit"],0)+r["count"]
    totals={y:sum(z.values()) for y,z in categories.items()}
    return dict(rows=len(rows),years=totals,year_category=categories,units=units,integrated_66_to_65=str(Fraction(categories["66"]["allocation-office ICT"],categories["65"]["allocation-office ICT"]+categories["65"]["public-service ICT"])),allocation_ict_66_to_65=str(Fraction(categories["66"]["allocation-office ICT"],categories["65"]["allocation-office ICT"])))
if __name__=="__main__": print(json.dumps(result(),sort_keys=True))
