"""Original offline review, no operational claim."""
import json
from pathlib import Path
from pathlib import Path
def evaluate(r):
    same=all(r["left_"+k]==r["right_"+k] and r["left_"+k] not in ("unknown",None) for k in ("scope","category","period"))
    return "comparison_candidate" if same and r["id_join"] is True else "hold"
def historical_markers():
    p=Path(__file__).resolve().parents[1]/"02-Design-and-Architecture/pre_feasibility"
    ldd=json.loads((p/"na_phu_resource_reference.json").read_text())["ldd"]
    doae=json.loads((p/"yangsi_water_asset_count_audit_fixture.json").read_text())["cases"][0]
    return ldd["public_borehole_records"]+ldd["private_borehole_records"],doae["counts"][3]

def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "02-Design-and-Architecture/pre_feasibility/kc_awg_inventory_comparison_gate_fixture.json").read_text(encoding="utf-8"))["cases"]

if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
    assert historical_markers()==(8,49)
