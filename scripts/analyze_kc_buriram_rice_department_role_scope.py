"""Historical rice seed-support roles, no actual production or stock."""
import json, hashlib
from pathlib import Path
from fractions import Fraction
ROOT=Path(__file__).resolve().parents[1]
def result():
    f=json.loads((ROOT/"02-Design-and-Architecture/pre_feasibility/kc_buriram_rice_department_role_scope_fixture.json").read_text())
    prior=(ROOT/f["prior_path"]).read_bytes()
    assert hashlib.sha1(b"blob "+str(len(prior)).encode()+b"\0"+prior).hexdigest()==f["prior_blob"]
    rows=f["rows"]; categories={}; units={}
    for r in rows:
        y=str(r["fy"]); cat=r["category"]
        z=categories.setdefault(y,{}); z[cat]=z.get(cat,0)+r["budget_thb"]
        u=units.setdefault(y,{}); u[r["unit"]]=u.get(r["unit"],0)+r["count"]
    totals={y:sum(z.values()) for y,z in categories.items()}
    a,b,c=rows
    return dict(rows=len(rows),years=totals,year_category=categories,units=units,community_share=str(Fraction(categories["64"]["community/large field"],totals["64"])),seed_capacity_share=str(Fraction(categories["64"]["seed production capacity"],totals["64"])),conditional_seed_cleaning_budget_per_listed_unit=str(Fraction(a["budget_thb"],a["count"])),lab_vs_meeting_nominal=str(Fraction(c["budget_thb"],b["budget_thb"])))
if __name__=="__main__": print(json.dumps(result(),sort_keys=True))
