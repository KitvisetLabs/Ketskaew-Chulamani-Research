"""Original offline evidence fixture; no operational claim."""
import json
from pathlib import Path
def evaluate(r):
    sign=None
    if r["type"]=="DTM" and r["datum"] is True and r["quality"] is True:
        if r["delta"]-r["error"]>0: sign="positive"
        elif r["delta"]+r["error"]<0: sign="negative"
    return dict(synthetic_sign=sign,actual_elevation=None,actual_drainage=None,actual_rights=None,peace_effect=None,hold=True)
def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "02-Design-and-Architecture/pre_feasibility/kc_ban_du_terrain_resolution_scope_fixture.json").read_text(encoding="utf-8"))["cases"]
if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
