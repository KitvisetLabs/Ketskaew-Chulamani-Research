"""Original offline evidence fixture; no operational claim."""
import json
from pathlib import Path
from fractions import Fraction
def evaluate(r):
    if r["stage"]!="synthetic_paired" or r["coliform"]!=0 or r["matched_after"] is not True:
        return "hold_quality"
    return "qualified_review_only" if r["kc_site"] is True else "hold_site"
def source_ratio():
    return Fraction("0.16")/Fraction("1.38"),Fraction("50.2")/Fraction("345")

def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "02-Design-and-Architecture/pre_feasibility/subsurface_quality_energy_stage_boundary_fixture.json").read_text(encoding="utf-8"))["cases"]

if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
    assert tuple(map(str,source_ratio()))==("8/69","251/1725")
