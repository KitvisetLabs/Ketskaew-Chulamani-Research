import json
from pathlib import Path
from fractions import Fraction
from datetime import date

def load():
    p=Path(__file__).resolve().parents[1]/"02-Design-and-Architecture/pre_feasibility/kc_na_pho_network_target_scope_fixture.json"
    return json.loads(p.read_text(encoding="utf-8"))

def analyze(data):
    rows=data["source"]["rows"]
    local=[r for r in rows if r["tambon"]=="Ban Du"]
    overlap={r["name"] for r in rows}&set(data["comparison"]["selected_names"])
    days=[date.fromisoformat(r["date"]) for r in rows]
    return {"target_slots":sum(r["target"] for r in rows),"ban_du_slots":sum(r["target"] for r in local),
            "nominal_share":Fraction(sum(r["target"] for r in local),sum(r["target"] for r in rows)),
            "selected_name_overlap":len(overlap),"date_span_days":(max(days)-min(days)).days,
            "actual_participants":None,"actual_outcomes":None}

if __name__=="__main__":
    print(analyze(load()))
