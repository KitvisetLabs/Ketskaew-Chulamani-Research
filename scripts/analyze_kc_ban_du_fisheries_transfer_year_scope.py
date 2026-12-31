"""Original historical list scope control. No site entitlement or delivery claim."""
from collections import Counter
import json
from pathlib import Path

def fixture():
    return json.loads((Path(__file__).resolve().parents[1]/"02-Design-and-Architecture/pre_feasibility/kc_ban_du_fisheries_transfer_year_scope_fixture.json").read_text(encoding="utf-8"))

def evaluate(rows):
    ban_du=[r for r in rows if r["tambon"]=="บ้านดู่"]
    villages={r["village"] for r in rows}
    conflicts=sorted(v for v in villages if len({r["tambon"] for r in rows if r["village"]==v})>1)
    # Composite key refers to a documentary row, not a cadastral or hydraulic asset.
    row_keys={(r["row_year_be"],r["tambon"],r["moo"],r["village"],r["source_name"]) for r in ban_du}
    # Asset identity still requires independent immutable ID; no matching IDs in source.
    # No independent matching site asset is present in this fixture.
    assert all(r["asset_id"] is None for r in ban_du)
    return {"selected_rows":len(rows),"ban_du_rows":len(ban_du),
            "ban_du_row_years":dict(Counter(str(r["row_year_be"]) for r in ban_du)),
            "distinct_ban_du_village_labels":len({r["village"] for r in ban_du}),
            "distinct_ban_du_row_keys":len(row_keys),"same_village_label_cross_tambon_conflicts":conflicts,
            "confirmed_asset_matches":0}

if __name__=="__main__":
    f=fixture()
    r=evaluate(f["observed_rows"])
    assert r==f["expected_counts"], r
    print(r)
