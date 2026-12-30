"""Original offline evidence fixture; no operational claim."""
import json
from pathlib import Path
def evaluate(r):
    rows=r["items"]
    lengths=[v for x in rows for v in x["lengths"]]
    return {"row_count":len(rows),"named_or_open_segments":len(lengths),"known_lengths_m":sum(v for v in lengths if v is not None),"missing_length_scopes":sum(v is None for v in lengths),"budget_cell_sum":sum(sum(x["budget"]) for x in rows),"actual_connection":None,"site_water":None,"peace_efficacy":None}
def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "02-Design-and-Architecture/pre_feasibility/kc_na_pho_historical_intended_service_boundaries_fixture.json").read_text(encoding="utf-8"))["cases"]
if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
