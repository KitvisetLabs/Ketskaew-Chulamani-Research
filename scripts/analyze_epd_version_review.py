"""KC-CF-R21 registry/PDF PCR concordance preflight, not EPD verification or comparison."""
from pathlib import Path
import json
FIXTURE=Path(__file__).resolve().parents[1]/"02-Design-and-Architecture/pre_feasibility/epd_version_review.json"
def check_pcr(record):
    a,b=record.get("catalog_pcr"),record.get("pdf_pcr")
    if not isinstance(a,str) or not isinstance(b,str) or not a or not b:
        return "hold_missing_version"
    if a!=b:
        return "hold_version_discrepancy"
    return "version_label_match_only"
if __name__=="__main__":
    d=json.loads(FIXTURE.read_text())
    assert all(v is None for v in d["actual"].values())
    for r in d["records"]:
        result=check_pcr(r)
        assert result=="hold_version_discrepancy"
        print(r["id"],r["catalog_pcr"],r["pdf_pcr"],result)
