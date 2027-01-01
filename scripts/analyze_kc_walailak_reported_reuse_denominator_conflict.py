"""Original offline evidence fixture; no operational claim."""
import json
from pathlib import Path
def evaluate(r):
    a=r["annual"]*.8*.95/r["days"]
    b=r["daily"]*.8*.95
    return [round(a,2),round(b,2),round(b/a,2),76]
def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "02-Design-and-Architecture/pre_feasibility/kc_walailak_reported_reuse_denominator_conflict_fixture.json").read_text(encoding="utf-8"))["cases"]
if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
