import json,itertools,collections
from pathlib import Path
P=Path(__file__).resolve().parents[1]/"02-Design-and-Architecture/pre_feasibility/kc_temporal_group_pair_overlap_bounds_fixture.json"
def analyze(d):
    g1,g2=[set(g) for g in d["groups"]]
    sets=[[set(x) for x in itertools.combinations(range(1,d["slots"]+1),m)] for m in d["marginals"]]
    count=0;result=collections.defaultdict(collections.Counter)
    for a,b,c in itertools.product(*sets):
        if [len(a&b),len(a&c),len(b&c)]!=d["pairwise"]:continue
        count+=1
        key=str(len(a&b&g1));joint=a&b&c
        result[key][f"{len(joint&g1)},{len(joint&g2)}"]+=1
    pairs=[tuple(map(int,k.split(","))) for k in result["1"]]
    return dict(global_count=count,group1_route_opening={k:dict(sorted(v.items())) for k,v in sorted(result.items())},group1_pair1_joint_bounds=[[min(x[i] for x in pairs),max(x[i] for x in pairs)] for i in (0,1)],actual=None)
if __name__=="__main__":
    d=json.loads(P.read_text(encoding="utf-8"));r=analyze(d);assert r==d["expected"],r
    print(r)
