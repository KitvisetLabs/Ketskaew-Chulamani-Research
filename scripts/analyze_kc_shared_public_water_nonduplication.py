"""Original offline evidence fixture; no operational claim."""
import json
from pathlib import Path
from analyze_kc_na_phu_nong_chum_residual_gate import evaluate as single
def evaluate(r):
    if not all(isinstance(r[k],int) and not isinstance(r[k],bool) and r[k]>=0 for k in ("x","y")) or r["x"]+r["y"]>60:
        return {"state":"hold","unmet_l":None,"actual_supply":None}
    v=[single({"public_l":r[k],"commissioned":r["eligible"],"eligible":r["eligible"],"quality":r["eligible"]})["unmet_l"] for k in ("x","y")]
    return {"state":"review_only" if r["eligible"] is True else "hold","unmet_l":sum(v),"actual_supply":None}

def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "02-Design-and-Architecture/pre_feasibility/kc_shared_public_water_nonduplication_fixture.json").read_text(encoding="utf-8"))["cases"]
if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
