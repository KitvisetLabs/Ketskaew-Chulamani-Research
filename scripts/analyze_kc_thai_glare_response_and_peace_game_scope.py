"""Original offline evidence fixture; no operational claim."""
import json
from pathlib import Path
def evaluate(r):
    n=sum(r["comfort"])
    matched=n==sum(r["glare"])
    return {"n":n,"counts_match":matched,"glare_absent_pct":round(100*r["glare"][0]/n,2) if matched else None,"glare_present_pct":round(100*r["glare"][1]/n,2) if matched else None,"overlap_pct":round(100*r["overlap"]/n,2) if matched else None,"game_total":sum(r["game_n"]),"actual_glare":None,"causal_peace":None,"rights":"hold" if r["rights"] is False else "unknown" if r["rights"] is None else "review_only"}
def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "02-Design-and-Architecture/pre_feasibility/kc_thai_glare_response_and_peace_game_scope_fixture.json").read_text(encoding="utf-8"))["cases"]
if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
