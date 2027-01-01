"""Original offline evidence fixture; no operational claim."""
import json
from pathlib import Path
from fractions import Fraction
from analyze_kc_awg_interval_robust_acceptance import evaluate as independent_review
def evaluate(r):
    base={"daily":r["a"],"weekly":r["b"],"rights":r["rights"],"safety":r["safety"]}
    independent=independent_review(base)
    if independent[2] in ("stop","hold"):
        return independent
    if r["relation"]!="shared" or r["shared_evidence"] is not True or r["a"]!=r["b"]:
        return independent
    lo,hi=(320*Fraction(f) for f in r["a"])
    return [str(lo),str(hi),"conditional_daily" if lo>0 else "indeterminate"]

def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "02-Design-and-Architecture/pre_feasibility/kc_awg_joint_acceptance_dependency_fixture.json").read_text(encoding="utf-8"))["cases"]

if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
