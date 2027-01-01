"""Original offline evidence fixture; no operational claim."""
import json
from pathlib import Path
def evaluate(r):
    c,t,c28,t28=(r[k] for k in ("c","t","c28","t28"))
    return {"same_age_percent":round((t-c)/c*100,6) if c is not None and c else None,"control_fraction":round(c/c28,6) if c is not None else None,"test_fraction":round(t/t28,6),"actual_approval":None}

def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "02-Design-and-Architecture/pre_feasibility/kc_rmut_companion_concrete_age_scope_fixture.json").read_text(encoding="utf-8"))["cases"]
if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
