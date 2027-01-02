"""Historical provincial cooperative office role-year budget, not actual delivery."""
import json, hashlib
from pathlib import Path
from fractions import Fraction
ROOT=Path(__file__).resolve().parents[1]
def result():
    f=json.loads((ROOT/"02-Design-and-Architecture/pre_feasibility/kc_buriram_cooperative_office_role_year_scope_fixture.json").read_text())
    prior=(ROOT/f["prior_path"]).read_bytes()
    assert hashlib.sha1(b"blob "+str(len(prior)).encode()+b"\0"+prior).hexdigest()==f["prior_blob"]
    rows=f["rows"]; categories={}; vehicles={}; vehicle_values={}; ict_units={}
    for r in rows:
        y=str(r["fy"]); cat=r["category"]
        z=categories.setdefault(y,{}); z[cat]=z.get(cat,0)+r["budget_thb"]
        if r["unit"]=="vehicle":
            vehicles[y]=r["count"]; vehicle_values[y]=str(Fraction(r["budget_thb"],r["count"]))
        if cat=="ICT":
            i=ict_units.setdefault(y,{}); unit=r["unit"]; i[unit]=i.get(unit,0)+r["count"]
    totals={y:sum(z.values()) for y,z in categories.items()}
    d={y:total+f["integrated_grant_reference"].get(y,0) for y,total in totals.items()}
    return dict(rows=len(rows),year_category=categories,basic_totals=totals,department_reconciled=d,vehicle_units=vehicles,vehicle_planned_thb_per_listed_unit=vehicle_values,ict_66_to_65=str(Fraction(categories["66"]["ICT"],categories["65"]["ICT"])),ict_units=ict_units,prior_integrated_grant_credit=0)
if __name__=="__main__": print(json.dumps(result(),sort_keys=True))
