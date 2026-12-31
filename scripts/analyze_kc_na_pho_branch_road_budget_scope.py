import json
from fractions import Fraction
from pathlib import Path
FIXTURE = Path(__file__).resolve().parents[1] / "02-Design-and-Architecture/pre_feasibility/kc_na_pho_branch_road_budget_scope_fixture.json"
def analyze():
    data=json.loads(FIXTURE.read_text())
    rows=data["sources"]
    later=[r for r in rows if r["year_be"]==2565]
    groups={}
    for r in later:
        key=(r["road"],r["junction"],r["role"],r["unit"],r["quantity"],r["budget_thb"])
        groups.setdefault(key,[]).append(r)
    return dict(document_rows=len(later), provisional_groups=len(groups),
                naive_sum=sum(r["budget_thb"] for r in later),
                grouped_nominal_sum=sum(key[-1] for key in groups),
                historical_branch_ratio=Fraction(later[0]["budget_thb"],rows[0]["budget_thb"]),
                branches_with_safety_equal=groups[("BR.5030","BR.5024","safety","place",1,3000000)][0]["road"] != groups[("BR.5024",None,"safety","place",1,3000000)][0]["road"],
                actual_spend=data["actual_spend"])
if __name__ == "__main__":
    print(analyze())
