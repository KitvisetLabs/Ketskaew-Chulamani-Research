import json
from pathlib import Path
P=Path(__file__).resolve().parents[1]/"02-Design-and-Architecture/pre_feasibility/kc_buriram_building_support_role_history_fixture.json"
def analyze(d):
    construction=[];renovation=[];cr=[];rr=[];br=[];sr=[];research=[];store=[]
    for s in d["sources"]:
        c=sum(x["budget"] for x in s["construction"]);r=sum(x["budget"] for x in s["renovation"])
        construction.append(c);renovation.append(r);cr.append(len(s["construction"]));rr.append(len(s["renovation"]))
        br.append(s["building_heading"]-c-r)
        sr.append(s["support_heading"]-s["building_heading"]-s["equipment"])
        for x in s["construction"]:
            (research if x["role"]=="research/testing building" else store).append(x["budget"])
    return dict(construction=construction,renovation=renovation,construction_rows=cr,renovation_rows=rr,building_residuals=br,support_residuals=sr,same_labeled_research_budget=research,store_budget=store)
if __name__=="__main__":
    d=json.loads(P.read_text(encoding="utf-8"))
    r=analyze(d);assert r==d["expected"],r
    print(r)
