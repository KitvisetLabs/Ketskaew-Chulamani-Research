"""Original offline evidence fixture; no operational claim."""
import json
from pathlib import Path
def evaluate(r):
    c,t,ci,cf,ti,tf=(r[k] for k in ("c","t","ci","cf","ti","tf"))
    return {"strength_percent":round((t-c)/c*100,6) if None not in (c,t) and c else None,"initial_difference_min":ti-ci if None not in (ti,ci) else None,"final_difference_min":tf-cf if None not in (tf,cf) else None,"interval_difference_min":(tf-ti)-(cf-ci) if None not in (ci,cf,ti,tf) else None,"actual_approval":None}

def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "02-Design-and-Architecture/pre_feasibility/kc_rmut_condensate_concrete_endpoint_scope_fixture.json").read_text(encoding="utf-8"))["cases"]
if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
