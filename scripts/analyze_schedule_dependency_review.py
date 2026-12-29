"""R22 unitless abstract review DAG, no actual construction schedule."""
from pathlib import Path
import json
FIXTURE=Path(__file__).resolve().parents[1]/"02-Design-and-Architecture/pre_feasibility/schedule_dependency_review.json"

def earliest(nodes):
    if any(n[1] is None for n in nodes):
        return None
    table={key:(duration,deps) for key,duration,deps in nodes}
    if not table or len(table)!=len(nodes) or any(type(d) is not int or d<0 for d,_ in table.values()):
        raise ValueError("invalid toy node/duration")
    completed={}; visiting=set()
    def finish(key):
        if key in completed:
            return completed[key]
        if key in visiting or key not in table:
            raise ValueError("cycle or missing predecessor")
        visiting.add(key)
        duration,deps=table[key]
        completed[key]=duration+max((finish(dep) for dep in deps),default=0)
        visiting.remove(key)
        return completed[key]
    return max(finish(key) for key in table)

if __name__=="__main__":
    d=json.loads(FIXTURE.read_text())
    assert all(v is None for v in d["actual"].values())
    for c in d["cases"]:
        result=earliest([[key,duration+c["delta"].get(key,0),deps] for key,duration,deps in d["nodes"]])
        assert result==c["expected"]
        print(c["id"],result)
