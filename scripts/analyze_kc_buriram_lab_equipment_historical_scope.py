import json
from pathlib import Path
FIXTURE=Path(__file__).resolve().parents[1]/"02-Design-and-Architecture/pre_feasibility/kc_buriram_lab_equipment_historical_scope_fixture.json"
def analyze():
    d=json.loads(FIXTURE.read_text()); a,b=d["groups"]; totals=[]; residuals=[]; parent_residuals=[]
    for g in (a,b):
        total=sum(r["budget_thb"] for r in g["rows"])
        totals.append(total); residuals.append(total-g["reported_equipment_thb"])
        parent_residuals.append(total+g["reported_other_construction_thb"]-g["reported_support_thb"])
    field_delta=b["rows"][0]["budget_thb"]-a["rows"][0]["budget_thb"]
    return dict(totals=totals,equipment_residuals=residuals,support_residuals=parent_residuals,field_delta=field_delta,
        selected_equipment_delta=totals[1]-totals[0],lab_same_unit=a["rows"][1]["unit"]==b["rows"][1]["unit"],
        actual_stock=d["actual_stock"],actual_spend=d["actual_spend"])
if __name__=="__main__":
    print(analyze())
