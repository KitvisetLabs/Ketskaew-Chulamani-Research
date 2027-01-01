"""Original offline evidence fixture, no live operation."""
import json
from pathlib import Path
import heapq
def evaluate(r):
    if r["open"] is not True:
        return None
    graph={}
    for a,b,d in r["edges"]:
        if type(d) is not int or d<0:
            return None
        graph.setdefault(a,[]).append((b,d))
        graph.setdefault(b,[]).append((a,d))
    q=[(0,"home")]
    seen=set()
    while q:
        d,node=heapq.heappop(q)
        if node in seen:
            continue
        seen.add(node)
        if node=="gate":
            return d
        for nxt,cost in graph.get(node,[]):
            if nxt not in seen:
                heapq.heappush(q,(d+cost,nxt))
    return None

def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "02-Design-and-Architecture/pre_feasibility/public_space_network_access_review_fixture.json").read_text(encoding="utf-8"))["cases"]

if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
