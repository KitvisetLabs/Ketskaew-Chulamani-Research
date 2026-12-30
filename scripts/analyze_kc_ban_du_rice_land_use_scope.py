"""Original offline evidence fixture; no operational claim."""
import json
from pathlib import Path
def evaluate(r):
    p=sum(r["potential"])
    a=sum(r["planted"])
    rem=r["remain"]
    selected=sum(rem[:2]) if all(type(v) is int for v in rem[:2]) else None
    return dict(total_potential=p,total_planted=a,all_difference=p-a,selected_remaining=selected,excluded_difference=p-a-selected if selected is not None else None,actual_available_land=None,rights=None,peace_effect=None,hold=True)
def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "02-Design-and-Architecture/pre_feasibility/kc_ban_du_rice_land_use_scope_fixture.json").read_text(encoding="utf-8"))["cases"]
if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
