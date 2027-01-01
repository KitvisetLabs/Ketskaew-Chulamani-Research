"""Original offline evidence fixture; no operational claim."""
import json
from pathlib import Path
def evaluate(r):
    if r["kind"]=="building":
        return {"arithmetic_gap":round(r["high"]-r["comparator"],2),"statistic_match":r["thai"]==r["english"],"relative_reduction":None,"site":None,"approved":False}
    return {"naive_sum":r["n1"]+r["n2"],"independent_randomized_count":None,"linked_trial_families":1 if r["linked"] else None,"efficacy":False}
def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "02-Design-and-Architecture/pre_feasibility/kc_co2_statistic_and_peace_cohort_dedup_fixture.json").read_text(encoding="utf-8"))["cases"]
if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
