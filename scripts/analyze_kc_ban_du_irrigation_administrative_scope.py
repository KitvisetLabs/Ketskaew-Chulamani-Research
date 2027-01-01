"""Original offline evidence fixture; no operational claim."""
import json
from pathlib import Path
def evaluate(r):
    d,b,s=(r[k] for k in ("district","ban_du","si_sawang"))
    matched=(b+s==d) if None not in (d,b,s) else None
    return dict(sum_match=matched,ban_du_share=round(100*b/d,2) if matched and d else None,site_water=None)
def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "02-Design-and-Architecture/pre_feasibility/kc_ban_du_irrigation_administrative_scope_fixture.json").read_text(encoding="utf-8"))["cases"]
if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
