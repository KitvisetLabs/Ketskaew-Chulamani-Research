"""Original offline evidence fixture; no operational claim."""
import json
from pathlib import Path
from fractions import Fraction
def evaluate(r):
    s=r["skills_passed"]-r["no_match"]-r["attrition"]
    actual=r["refugee_reported"]
    local=r["local_firm_worker_records"]
    return {"simple_flow_residual":s-actual,"pooled_records":actual+local,"local_record_share":str(Fraction(local,actual+local)),"actual_person_panel":None,"actual_kc_effect":None,"durable_peace":None,"actual_site_water":None}

def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "02-Design-and-Architecture/pre_feasibility/kc_peace_uganda_workplace_contact_scope_fixture.json").read_text(encoding="utf-8"))["cases"]
if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
