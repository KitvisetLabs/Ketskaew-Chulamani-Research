"""Original offline evidence fixture; no operational claim."""
import json
from pathlib import Path
def evaluate(r):
    days=r["days"]
    if days is None:return {"possible":None,"gross_lower_sufficient":None,"actual_kc_available":None}
    ext=r["stock"]+r["other"]
    return {"possible":8000*days+ext>=249000,"gross_lower_sufficient":6000*days+ext>=249000,"actual_kc_available":None}

def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "02-Design-and-Architecture/pre_feasibility/kc_baac_condensate_capacity_scope_fixture.json").read_text(encoding="utf-8"))["cases"]
if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
