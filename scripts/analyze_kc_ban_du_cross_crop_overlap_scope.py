"""Original offline evidence fixture; no operational claim."""
import json
from pathlib import Path
def evaluate(r):
    a=r["values"]
    return dict(naive_sum=sum(a),conditional_union_bounds=[max(a),sum(a)] if r["common_scope"] is True else None,actual_unique_land=None,rights=None,peace_effect=None,hold=True)
def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "02-Design-and-Architecture/pre_feasibility/kc_ban_du_cross_crop_overlap_scope_fixture.json").read_text(encoding="utf-8"))["cases"]
if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
