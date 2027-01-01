"""Original offline evidence fixture; no operational claim."""
import json
from pathlib import Path
from fractions import Fraction
def evaluate(r):
    invited,pool,randomized=(r[k] for k in ("invited","pool","randomized"))
    groups=r["arms"]
    return {"pool_share":str(Fraction(pool,invited)),"randomized_pool_share":str(Fraction(randomized,pool)),"not_in_experimental_subset":pool-randomized,"arm_sum":sum(groups),"arm_sum_matches_randomized":sum(groups)==randomized,"all_pool_assigned":sum(groups)==pool,"actual_kc_effect":None,"durable_peace":None,"actual_site_supply":None}

def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "02-Design-and-Architecture/pre_feasibility/kc_peace_perspective_giving_randomized_subset_scope_fixture.json").read_text(encoding="utf-8"))["cases"]
if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
