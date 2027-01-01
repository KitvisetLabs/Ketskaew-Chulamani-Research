"""Original offline evidence fixture; no operational claim."""
import json
from pathlib import Path
def evaluate(r):
    return {"emotional_pct":round(100*r["emotion"]/r["n"],2),"recommend_pct":round(100*r["recommend"]/r["n"],2),"obstruct_pct":round(100*r["obstruct"]/r["n"],2),"small_equiv_pct":round(100*r["equivalent_small"]/r["total"],2),"rights":"hold" if r["rights"] is False else "unknown" if r["rights"] is None else "review_only","peace":None}
def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "02-Design-and-Architecture/pre_feasibility/peace_museum_emotion_equivalence_fixture.json").read_text(encoding="utf-8"))["cases"]
if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
