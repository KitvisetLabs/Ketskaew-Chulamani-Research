"""KC-CF-R18: synthetic end-of-year present-value model; source/limits in fixture."""
import json
import math
from pathlib import Path
FIXTURE = Path(__file__).resolve().parents[1] / "02-Design-and-Architecture/pre_feasibility/lifecycle_cost_review.json"

def present_value(cash, rate, comparable_service):
    if comparable_service is not True or cash is None or rate is None or any(x is None for x in cash):
        return None
    if not cash or type(rate) not in (float,int) or not math.isfinite(rate) or rate < 0 or any(type(x) not in (float,int) or not math.isfinite(x) or x < 0 for x in cash):
        raise ValueError("outside nonnegative finite toy subset")
    return sum(x / (1 + rate)**t for t, x in enumerate(cash))

if __name__ == "__main__":
    data = json.loads(FIXTURE.read_text())
    for s in data["scenarios"]:
        result = present_value(s["cash"],s["rate"],s["comparable_service"])
        assert (result is None if s["expected"] is None else math.isclose(result,s["expected"]))
        print(s["id"], result)
