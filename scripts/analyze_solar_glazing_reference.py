"""KC-CF-R20 simplified solar fraction bookkeeping, not engineering load calculation."""
import json
import math
from pathlib import Path
FIXTURE=Path(__file__).resolve().parents[1]/"02-Design-and-Architecture/pre_feasibility/solar_glazing_reference.json"

def admitted(g,incident_w):
    if g is None or incident_w is None:
        return None
    if any(type(x) not in (int,float) or not math.isfinite(x) for x in (g,incident_w)) or not 0<=g<=1 or incident_w<0:
        raise ValueError("outside scalar reference subset")
    return g*incident_w

if __name__=="__main__":
    d=json.loads(FIXTURE.read_text())
    assert all(v is None for v in d["actual"].values())
    for c in d["scenarios"]:
        result=admitted(c["g"],c["incident_w"])
        expected=c["expected"]
        assert result is None if expected is None else math.isclose(result,expected)
        print(c["id"],result)
