"""Original offline evidence fixture; no operational claim."""
import json
from pathlib import Path
from decimal import Decimal as D
def evaluate(r):
    a,b,c=map(D,(r["normative_mean"],r["institution_mean"],r["control_mean"]))
    f=D(r["f"])
    eta=(D(r["df1"])*f)/(D(r["df1"])*f+D(r["df2"]))
    return {"normative_minus_institution":str(a-b),"normative_minus_control":str(a-c),"conditional_eta_squared_3dp":str(eta.quantize(D(".001"))),"printed_eta_squared":r["printed_eta"],"actual_kc_effect":None,"durable_peace":None,"site_permission":None}

def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "02-Design-and-Architecture/pre_feasibility/kc_peace_kosovo_apology_reported_outcome_scope_fixture.json").read_text(encoding="utf-8"))["cases"]
if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
