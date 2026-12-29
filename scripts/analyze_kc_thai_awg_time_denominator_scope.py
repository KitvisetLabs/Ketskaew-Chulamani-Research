"""Original offline evidence fixture; no operational claim."""
import json
from pathlib import Path
def evaluate(r):
    valid=r["h"] is not None and r["h"]>0 and r["comparable"] is True
    return {"conditional_daily_ml":round(r["ml"]*24/r["h"],6) if valid else None,"actual_kc_supply":None}

def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "02-Design-and-Architecture/pre_feasibility/kc_thai_awg_time_denominator_scope_fixture.json").read_text(encoding="utf-8"))["cases"]
if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
