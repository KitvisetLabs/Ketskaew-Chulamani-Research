"""Original offline evidence review; no operational claim."""
import json
from pathlib import Path
from decimal import Decimal
def evaluate(r):
    total=sum((Decimal(x) for x in r["values"]),Decimal(0))
    return [format(total,".2f"),format(total-Decimal(r["reported"]),".2f")]
def na_phu_yield():
    reported=Decimal("0.4")
    computed=Decimal("438.72")/Decimal("10555.56")
    return format(computed,".8f"),computed<reported/2

def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "02-Design-and-Architecture/pre_feasibility/yangsi_rice_data_reconciliation_fixture.json").read_text(encoding="utf-8"))["cases"]

if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
    assert na_phu_yield()==("0.04156293",True)
