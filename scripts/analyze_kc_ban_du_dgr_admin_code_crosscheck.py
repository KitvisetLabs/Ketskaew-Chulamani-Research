"""Historical code conflict screen, no administrative/legal inference."""
import json
from pathlib import Path

def fixture():
    path=Path(__file__).resolve().parents[1]/"02-Design-and-Architecture/pre_feasibility/kc_ban_du_dgr_admin_code_crosscheck_fixture.json"
    return json.loads(path.read_text(encoding="utf-8"))

def evaluate(f):
    rows=f["selected_rows"]
    present=[r for r in rows if r["village_code"] is not None]
    agree=[r for r in present if f["code_labels"].get(r["village_code"][:6])==r["reported_tambon"]]
    conflict=[r["row"] for r in present if r not in agree]
    return {"rows":len(rows),"code_present":len(present),"conditional_prefix_agreement":len(agree),"conditional_conflicts":conflict,"missing":[r["row"] for r in rows if r not in present],"shared_postcode":len(set(f["postal_codes"].values()))==1,"actual_asset_matches":None}

if __name__=="__main__":
    f=fixture()
    result=evaluate(f)
    assert result==f["expected"],result
    print(result)
