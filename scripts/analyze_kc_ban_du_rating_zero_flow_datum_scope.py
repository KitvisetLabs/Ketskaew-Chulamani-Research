"""Original offline evidence fixture; no operational claim."""
import json
from pathlib import Path
from decimal import Decimal as D
def evaluate(r):
    bed=D(r["bed"])
    zero=D(r["zero"])
    same=r["same_datum"]
    return {"difference_m":str(zero-bed) if same else None,"datum_consistent":same,"zero_not_below_bed":zero>=bed if same else None,"actual_m108_zero":None,"actual_site_supply":None,"permission":None,"peace_effect":None}

def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "02-Design-and-Architecture/pre_feasibility/kc_ban_du_rating_zero_flow_datum_scope_fixture.json").read_text(encoding="utf-8"))["cases"]
if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
