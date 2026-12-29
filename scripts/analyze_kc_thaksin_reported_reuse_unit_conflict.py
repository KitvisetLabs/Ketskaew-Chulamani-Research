"""Original offline evidence fixture; no operational claim."""
import json
from pathlib import Path
def evaluate(r):
    truck=r["trucks"]*r["liters_each"]/1000
    return [truck,round(r["reuse"]/truck,4),None if r["total_liters"] is None else r["total_liters"]/1000]
def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "02-Design-and-Architecture/pre_feasibility/kc_thaksin_reported_reuse_unit_conflict_fixture.json").read_text(encoding="utf-8"))["cases"]
if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
