"""Original offline evidence fixture; no operational claim."""
import json
from pathlib import Path
def evaluate(r):
    if r["kind"]=="building":
        return {"same_volume":r["volume_a"]==r["volume_b"],"matched_months":r["months_a"]==r["months_b"],"design_effect":None,"approved":False}
    return {"survey_rct_ratio":round(r["cross_section"]/r["rct"],2),"additional_randomized":False,"no_unobserved_difference_verified":False,"kc_efficacy":False}
def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "02-Design-and-Architecture/pre_feasibility/kc_ventilation_time_and_peace_fusion_scope_fixture.json").read_text(encoding="utf-8"))["cases"]
if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
