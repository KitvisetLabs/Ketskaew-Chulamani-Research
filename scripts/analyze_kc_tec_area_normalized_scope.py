"""Original offline evidence fixture; no operational claim."""
import json
from pathlib import Path
def evaluate(r):
    if r["quality"] is not True:
        return "hold"
    if r["gross_a"]>r["gross_b"] and r["gross_a"]/r["area_a"]<r["gross_b"]/r["area_b"]:
        return "gross_up_density_down"
    return "other"
def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "02-Design-and-Architecture/pre_feasibility/kc_tec_area_normalized_scope_fixture.json").read_text(encoding="utf-8"))["cases"]
if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
