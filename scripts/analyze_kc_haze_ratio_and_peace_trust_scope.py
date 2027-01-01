"""Original offline evidence fixture; no operational claim."""
import json
from pathlib import Path
def evaluate(r):
    if r["kind"]=="ratio":
        ratio=round(r["indoor"]/r["outdoor"],2)
        return {"ratio":ratio,"reported_round_match":ratio==r["reported"],"site":None,"approved":False}
    if r["kind"]=="direction":
        return {"absolute_haze_over_nonhaze":round(r["haze"]/r["nonhaze"],2),"relative_direction_differs":(r["haze"]>r["nonhaze"])!=(r["haze_ratio"]>r["nonhaze_ratio"]),"outdoor_inferred":None,"approved":False}
    return {"behavior_verified":r["behavior_significant"],"grievance_hold":r["perceived_discrimination_increase"],"actual_discrimination":None,"kc_efficacy":False}
def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "02-Design-and-Architecture/pre_feasibility/kc_haze_ratio_and_peace_trust_scope_fixture.json").read_text(encoding="utf-8"))["cases"]
if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
