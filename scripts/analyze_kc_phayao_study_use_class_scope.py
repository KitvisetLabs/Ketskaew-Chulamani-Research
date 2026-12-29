"""Original offline evidence fixture; no operational claim."""
import json
from pathlib import Path
def evaluate(r):
    remainder=r["total"]-r["production"]
    return [remainder,remainder==r["excluded"]]
def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "02-Design-and-Architecture/pre_feasibility/kc_phayao_study_use_class_scope_fixture.json").read_text(encoding="utf-8"))["cases"]
if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
