"""Original offline evidence fixture; no operational claim."""
import json
from pathlib import Path
def evaluate(r):
    if r["kind"]=="energy":
        share=r["share"]
        return {"total_low":round(share*r["lo"],2) if share is not None else None,"total_high":round(share*r["hi"],2) if share is not None else None,"site":None,"approved":False}
    return {"sample_pct":round(100*r["sample"]/r["planned"],2),"prior_point":round(r["no_prior"]+r["difference"],2),"prior_p":None,"efficacy":False}
def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "02-Design-and-Architecture/pre_feasibility/kc_north_shading_and_peace_contact_scope_fixture.json").read_text(encoding="utf-8"))["cases"]
if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
