import json
from pathlib import Path
FIXTURE=Path(__file__).resolve().parents[1]/"02-Design-and-Architecture/pre_feasibility/kc_buriram_support_activity_history_fixture.json"
def analyze():
    d=json.loads(FIXTURE.read_text()); groups={}
    for role in ("equipment","construction","renovation"):
        rows=[r for r in d["rows"] if r["role"]==role]; total=sum(r["budget_thb"] for r in rows)
        groups[role]=(total,sum(r["quantity"] for r in rows),total-d["reported_"+role+"_thb"])
    total=sum(g[0] for g in groups.values())
    return dict(groups=groups,total=total,support_residual=total-d["reported_support_thb"],
        output_residual=total+d["reported_medium_bridge_thb"]-d["reported_development_output_thb"],
        support_delta_63_to_65=total-d["historical_support"][0]["support_thb"],
        support_delta_65_to_66=d["historical_support"][1]["support_thb"]-total,
        actual_stock=d["actual_stock"],actual_spend=d["actual_spend"])
if __name__=="__main__":
    print(analyze())
