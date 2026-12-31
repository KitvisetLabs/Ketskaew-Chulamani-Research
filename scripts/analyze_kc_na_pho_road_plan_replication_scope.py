import json
from pathlib import Path

def load():
    p=Path(__file__).resolve().parents[1]/"02-Design-and-Architecture/pre_feasibility/kc_na_pho_road_plan_replication_scope_fixture.json"
    return json.loads(p.read_text(encoding="utf-8"))

def analyze(data):
    rows=data["sources"]
    sums=[sum(r["km"] for r in s["routes"]) for s in rows]
    distinct={tuple((r["code"],r["destination"],r["km"]) for r in s["routes"]) for s in rows}
    napho=[r["km"] for s in rows for r in s["routes"] if r["destination"]=="Na Pho"]
    return {"document_sums":sums,"distinct_document_vectors":len(distinct),
            "na_pho_mentions":len(napho),"naive_na_pho_sum":sum(napho),"distinct_na_pho_distance_values":sorted(set(napho)),
            "actual_geometry":None,"actual_site_access":None}

if __name__=="__main__":
    print(analyze(load()))
