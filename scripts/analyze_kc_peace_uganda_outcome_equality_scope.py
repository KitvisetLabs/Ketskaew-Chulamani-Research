"""Original offline evidence fixture; no operational claim."""
import json
from pathlib import Path
from decimal import Decimal as D
def evaluate(r):
    a,b=map(D,(r["local_coef"],r["refugee_coef"]))
    p1,p2,pdiff=map(D,(r["local_p"],r["refugee_p"],r["equality_p"]))
    return {"coef_difference":str(a-b),"one_significant_at_005":(p1<D(".05"))!=(p2<D(".05")),"equality_rejected_at_005":pdiff<D(".05"),"reported_obs_reconstructed":2*r["pooled"]-r["missing_base"]-r["missing_end"],"actual_kc_effect":None,"durable_peace":None,"site_permission":None}

def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "02-Design-and-Architecture/pre_feasibility/kc_peace_uganda_outcome_equality_scope_fixture.json").read_text(encoding="utf-8"))["cases"]
if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
