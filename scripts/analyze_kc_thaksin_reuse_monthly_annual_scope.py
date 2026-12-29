"""Original offline evidence fixture; no operational claim."""
import json
from pathlib import Path
def evaluate(r):
    annual=None if r["months"] is None else r["monthly"]*r["months"]
    return [annual,None if annual is None or r["total"] is None else round(annual/r["total"],2)]
def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "02-Design-and-Architecture/pre_feasibility/kc_thaksin_reuse_monthly_annual_scope_fixture.json").read_text(encoding="utf-8"))["cases"]
if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
