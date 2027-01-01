"""Original offline evidence fixture; no operational claim."""
import json
from pathlib import Path
from decimal import Decimal as D
def evaluate(r):
    counts=r["reported_randomized_counts"]
    same=r["same_cohort_signature"]
    dqi=list(map(D,r["dqi_means"]))
    return {"naive_sum":sum(counts),"known_unique_if_same_cohort":counts[0] if same is True else None,"dqi_treatment_minus_story":str(dqi[0]-dqi[1]),"dqi_treatment_minus_free":str(dqi[0]-dqi[2]),"actual_kc_effect":None,"durable_peace":None,"site_supply":None}

def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "02-Design-and-Architecture/pre_feasibility/kc_peace_discourse_quality_shared_cohort_fixture.json").read_text(encoding="utf-8"))["cases"]
if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
