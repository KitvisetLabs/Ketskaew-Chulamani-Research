"""Historical cooperative grant budget categories, distinct planned units."""
import json, hashlib
from pathlib import Path
from fractions import Fraction
ROOT=Path(__file__).resolve().parents[1]
def result():
    f=json.loads((ROOT/"02-Design-and-Architecture/pre_feasibility/kc_buriram_cooperative_grants_parent_role_reconciliation_fixture.json").read_text())
    prior=(ROOT/f["prior_path"]).read_bytes()
    assert hashlib.sha1(b"blob "+str(len(prior)).encode()+b"\0"+prior).hexdigest()==f["prior_blob"]
    rows=f["rows"]; totals={}; units={}
    for r in rows:
        cat=r["category"]; totals[cat]=totals.get(cat,0)+r["budget_thb"]
        unit=r["unit"]; units[unit]=units.get(unit,0)+r["count"]
    equipment=[r for r in rows if r["category"]=="equipment"]
    construction=[r for r in rows if r["category"]=="construction"]
    integrated=sum(totals.values())
    selected=sum(r["budget_thb"] for r in rows if r["na_pho"])
    return dict(rows=len(rows),equipment_rows=len(equipment),construction_rows=len(construction),category_totals=totals,integrated_total=integrated,department_reconciled=integrated+f["basic_plan_thb"],units=units,na_pho_selected_thb=selected,na_pho_share_construction=str(Fraction(selected,totals["construction"])),na_pho_share_integrated=str(Fraction(selected,f["integrated_grant_parent_thb"])),na_pho_share_department=str(Fraction(selected,f["department_parent_thb"])),previous_comparator_rows=len(construction))
if __name__=="__main__": print(json.dumps(result(),sort_keys=True))
