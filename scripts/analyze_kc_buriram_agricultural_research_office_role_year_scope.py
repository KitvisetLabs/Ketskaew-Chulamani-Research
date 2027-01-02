"""Historical agricultural research office planned role/year, no actual operations."""
import json, hashlib
from pathlib import Path
from fractions import Fraction
ROOT=Path(__file__).resolve().parents[1]
def result():
    f=json.loads((ROOT/"02-Design-and-Architecture/pre_feasibility/kc_buriram_agricultural_research_office_role_year_scope_fixture.json").read_text())
    prior=(ROOT/f["prior_path"]).read_bytes()
    assert hashlib.sha1(b"blob "+str(len(prior)).encode()+b"\0"+prior).hexdigest()==f["prior_blob"]
    rows=f["rows"]; categories={}; units={}
    for r in rows:
        y=str(r["fy"]); cat=r["category"]
        z=categories.setdefault(y,{}); z[cat]=z.get(cat,0)+r["budget_thb"]
        u=units.setdefault(y,{}); u[r["unit"]]=u.get(r["unit"],0)+r["count"]
    totals={y:sum(z.values()) for y,z in categories.items()}
    utility=lambda y:sum(r["budget_thb"] for r in rows if r["fy"]==y and r["unit"]=="place")
    return dict(rows=len(rows),years=totals,year_category=categories,units=units,knowledge_nominal_66_to_65=str(Fraction(categories["66"]["knowledge-innovation"],categories["65"]["knowledge-innovation"])),quality_nominal_65_to_64=str(Fraction(categories["65"]["quality-standard"],categories["64"]["quality-standard"])),utility_planned_65_to_total=str(Fraction(utility(65),totals["65"])),utility_planned_66_to_total=str(Fraction(utility(66),totals["66"])))
if __name__=="__main__": print(json.dumps(result(),sort_keys=True))
