"""Original offline evidence fixture; no operational claim."""
import json
from pathlib import Path
def evaluate(r):
    ok=r["stage"]=="delivery" and r["ml"] is not None and r["operation"] is True and r["quality"] is True
    return {"state":"review_only" if ok else "hold","actual_kc_supply":None}

def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "02-Design-and-Architecture/pre_feasibility/kc_thai_awg_prototype_installation_scope_fixture.json").read_text(encoding="utf-8"))["cases"]
if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
