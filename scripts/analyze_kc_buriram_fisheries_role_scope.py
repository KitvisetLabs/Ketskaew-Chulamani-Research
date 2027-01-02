"""Historical fisheries planned role budget, no operations or production."""
import json, hashlib
from pathlib import Path
from fractions import Fraction
ROOT=Path(__file__).resolve().parents[1]
def result():
    f=json.loads((ROOT/"02-Design-and-Architecture/pre_feasibility/kc_buriram_fisheries_role_scope_fixture.json").read_text())
    prior=(ROOT/f["prior_path"]).read_bytes()
    assert hashlib.sha1(b"blob "+str(len(prior)).encode()+b"\0"+prior).hexdigest()==f["prior_blob"]
    rows=f["rows"]; categories={}; units={}
    for r in rows:
        cat=r["category"]; categories[cat]=categories.get(cat,0)+r["budget_thb"]
        unit=r["unit"]; units[unit]=units.get(unit,0)+r["count"]
    total=sum(categories.values()); strategic=categories["strategic-quality"]+categories["strategic-seed"]
    return dict(rows=len(rows),years={"66":total},categories=categories,units=units,strategic_total=strategic,strategic_share=str(Fraction(strategic,total)),basic_share=str(Fraction(categories["basic-service"],total)),quality_within_strategic=str(Fraction(categories["strategic-quality"],strategic)))
if __name__=="__main__": print(json.dumps(result(),sort_keys=True))
