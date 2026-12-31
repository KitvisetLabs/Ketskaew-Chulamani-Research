import json
from pathlib import Path
P=Path(__file__).resolve().parents[1]/"02-Design-and-Architecture/pre_feasibility/kc_buriram_maintenance_equipment_history_fixture.json"
def analyze(d):
    c=[];e=[];p=[];n=[];m=[]
    for s in d["sources"]:
        c.extend(x["heading"]-sum(x["rows"]) for x in s["categories"])
        e.append(s["equipment"]-sum(x["heading"] for x in s["categories"]))
        p.append(s["parent"]-s["land_works"]-s["equipment"])
        n.append(sum(len(x["rows"]) for x in s["categories"]))
        m.append(any(x["role"]=="machinery" for x in s["categories"]))
    return dict(category_residuals=c,equipment_residuals=e,parent_residuals=p,planned_item_rows=n,machinery_heading_present=m,equipment_delta_64_65=d["sources"][2]["equipment"]-d["sources"][1]["equipment"])
if __name__=="__main__":
    d=json.loads(P.read_text(encoding="utf-8"))
    r=analyze(d);assert r==d["expected"],r
    print(r)
