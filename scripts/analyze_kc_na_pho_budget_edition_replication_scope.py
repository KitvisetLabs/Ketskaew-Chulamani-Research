import json
from pathlib import Path

def load():
    p=Path(__file__).resolve().parents[1]/"02-Design-and-Architecture/pre_feasibility/kc_na_pho_budget_edition_replication_scope_fixture.json"
    return json.loads(p.read_text(encoding="utf-8"))

def analyze(data):
    docs=data["sources"]
    vectors=[tuple((r["road"],r["role"],r["budget_thb"]) for r in d["rows"]) for d in docs]
    names=[tuple(r["endpoint"] for r in d["rows"]) for d in docs]
    totals=[sum(r["budget_thb"] for r in d["rows"]) for d in docs]
    return {"document_count":len(docs),"distinct_amount_vectors":len(set(vectors)),
            "distinct_endpoint_vectors":len(set(names)),"totals":totals,"naive_sum":sum(totals),
            "name_mismatch_positions":sum(a!=b for a,b in zip(names[0],names[1])),
            "actual_spend":None,"actual_site_access":None}

if __name__=="__main__":
    print(analyze(load()))
