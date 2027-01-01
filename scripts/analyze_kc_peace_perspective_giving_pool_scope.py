"""Original offline evidence fixture; no operational claim."""
import json
from pathlib import Path
def evaluate(r):
    n=r["pool"]
    a=r["hypothetical_group_a"]
    b=r["hypothetical_group_b"]
    c=r["hypothetical_group_c"]
    complete=all(type(v) is int for v in (a,b,c))
    matches=complete and min(a,b,c)>=0 and a+b+c==n
    return {"hypothesis_partition_matches_pool":matches,"actual_group_sizes":None,"actual_kc_attitude_change":None,"durable_peace":None,"actual_site_supply":None,"permission":None}

def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "02-Design-and-Architecture/pre_feasibility/kc_peace_perspective_giving_pool_scope_fixture.json").read_text(encoding="utf-8"))["cases"]
if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
