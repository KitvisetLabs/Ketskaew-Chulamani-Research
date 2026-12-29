"""Original offline evidence fixture; no operational claim."""
import json
from pathlib import Path
def evaluate(r):
    public=r["public_l"] if all(r[k] is True for k in ("commissioned","eligible","quality")) else 0
    gap=max(0,100-40-public)
    awg=min(25,gap)
    return {"awg_l":awg,"unmet_l":gap-awg,"actual_supply":None}

def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "02-Design-and-Architecture/pre_feasibility/kc_na_phu_nong_chum_residual_gate_fixture.json").read_text(encoding="utf-8"))["cases"]
if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
