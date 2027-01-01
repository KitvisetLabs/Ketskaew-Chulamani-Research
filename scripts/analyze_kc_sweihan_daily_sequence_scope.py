"""Original offline evidence fixture; no operational claim."""
import json
from pathlib import Path
def evaluate(r):
    stock=r["opening"]
    shortage=0
    for incoming in r["daily"]:
        stock+=incoming
        withdrawal=min(stock,80)
        stock-=withdrawal
        shortage+=80-withdrawal
    return {"gross":sum(r["daily"]),"shortage":shortage,"closing":stock}
def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "02-Design-and-Architecture/pre_feasibility/kc_sweihan_daily_sequence_scope_fixture.json").read_text(encoding="utf-8"))["cases"]
if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
