"""Original offline evidence fixture; no operational claim."""
import json
from pathlib import Path
def evaluate(r):
    total=r["internal"]+r["external"]
    return [total,round(100*r["internal"]/total,2),round(100*r["external"]/total,2),round(100-r["printed_internal"]-r["printed_external"],2)]
def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "02-Design-and-Architecture/pre_feasibility/kc_phayao_water_supply_share_scope_fixture.json").read_text(encoding="utf-8"))["cases"]
if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
