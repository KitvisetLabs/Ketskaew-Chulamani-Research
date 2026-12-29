"""Original offline evidence fixture; no operational claim."""
import json
from pathlib import Path
def evaluate(r):
    bound=round(0.63+r["incoming"],6) if r["matched"] is True and r["incoming"] is not None else None
    return {"conditional_next_stock_g":bound,"actual_liquid":None,"actual_kc_supply":None}

def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "02-Design-and-Architecture/pre_feasibility/kc_film_finite_room_inventory_scope_fixture.json").read_text(encoding="utf-8"))["cases"]
if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
