"""Original offline evidence fixture; no operational claim."""
import json
from pathlib import Path
def evaluate(r):
    if r["kind"]=="building":
        return {"same_number":r["seconds"]==r["hours"],"time_unit_factor":3600,"dimension_match":r["english_dimension"]==r["body_dimension"],"verified_capacity":None,"approved":False}
    return {"belfast_sample_pct":round(100*r["belfast"]/r["belfast_sim"],2),"bradford_sample_pct":round(100*r["bradford"]/r["bradford_sim"],2),"randomized":False,"causal_claim":False,"kc_efficacy":False}
def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "02-Design-and-Architecture/pre_feasibility/kc_airflow_unit_and_peace_longitudinal_scope_fixture.json").read_text(encoding="utf-8"))["cases"]
if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
