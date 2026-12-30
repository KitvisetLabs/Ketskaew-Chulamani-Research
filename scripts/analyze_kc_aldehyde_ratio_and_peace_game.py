"""Original offline evidence fixture; no operational claim."""
import json
from pathlib import Path
def evaluate(r):
    q=round(r["indoor"]/r["outdoor"],2) if r["indoor"] is not None and r["outdoor"] else None
    return dict(ratio_of_means=q,difference=round(r["mean_ratio"]-q,2) if q is not None and r["mean_ratio"] is not None else None,site=None)
def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "02-Design-and-Architecture/pre_feasibility/kc_aldehyde_ratio_and_peace_game_fixture.json").read_text(encoding="utf-8"))["cases"]
if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
