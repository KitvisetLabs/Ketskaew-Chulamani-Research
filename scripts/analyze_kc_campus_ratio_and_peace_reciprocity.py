"""Original offline evidence fixture; no operational claim."""
import json
from pathlib import Path
def evaluate(r):
    if r["kind"]=="physical":
        return {"arithmetic_ratio":round(r["indoor_max"]/r["outdoor_max"],2),"paired_ratio":None,"site":None,"approved":False}
    if r["kind"]=="site":
        return {"sar_above_one":r["sar"]>1,"library_below_one":r["library"][1]<1,"absolute_exposure":None,"infiltration_verified":False,"approved":False}
    return {"sample":r["sample_a"]+r["sample_b"],"unconditional_reported":r["unconditional_positive"],"reciprocity_verified":r["conditional_significant"],"discussion_effect_verified":r["discussion_significant"],"kc_efficacy":False}
def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "02-Design-and-Architecture/pre_feasibility/kc_campus_ratio_and_peace_reciprocity_fixture.json").read_text(encoding="utf-8"))["cases"]
if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
