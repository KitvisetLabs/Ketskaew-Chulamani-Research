"""Original offline evidence fixture; no operational claim."""
import json
from pathlib import Path
def evaluate(r):
    matched=r["tender"]==r["winner"]
    status="different_records" if not matched else "hold_completion" if r["completion"] is not True else "stop" if r["voluntary_access"] is False else "hold_access" if r["voluntary_access"] is not True else "comparative_only"
    return dict(match=matched,record_status=status,site_access=None)
def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "02-Design-and-Architecture/pre_feasibility/kc_ban_du_public_works_stage_scope_fixture.json").read_text(encoding="utf-8"))["cases"]
if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
