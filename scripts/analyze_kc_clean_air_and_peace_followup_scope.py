"""Original offline evidence fixture; no operational claim."""
import json
from pathlib import Path
def evaluate(r):
    if r["kind"]=="physical":
        base=r["baseline"]
        c=r["comparison"]
        return {"difference":[round(v-c,2) for v in base],"conditional_pct":[round(100*(v-c)/v,2) for v in base],"exact_co2_delta":None,"site":None,"approved":False}
    return {"independent_trial_count":None,"mediation_delta_pp":round(r["mediation"]-r["comparison"],2),"both_delta_pp":round(r["both"]-r["comparison"],2),"added_dialogue_arithmetic_pp":round(r["both"]-r["mediation"],2),"added_dialogue_effect":None,"kc_efficacy":False}
def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "02-Design-and-Architecture/pre_feasibility/kc_clean_air_and_peace_followup_scope_fixture.json").read_text(encoding="utf-8"))["cases"]
if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
