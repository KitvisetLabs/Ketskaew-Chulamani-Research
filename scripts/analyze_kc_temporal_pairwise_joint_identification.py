import json,itertools,collections
from pathlib import Path
P=Path(__file__).resolve().parents[1]/"02-Design-and-Architecture/pre_feasibility/kc_temporal_pairwise_joint_identification_fixture.json"
def analyze(d):
    m=d["marginals"];n=d["slots"];p=d["pairwise"]
    sets=[[set(x) for x in itertools.combinations(range(1,n+1),m[k])] for k in ("route","opening","visitor")]
    distribution=collections.Counter();total=0
    for a,b,c in itertools.product(*sets):
        total+=1
        if (len(a&b),len(a&c),len(b&c))==(p["route_opening"],p["route_visitor"],p["opening_visitor"]):
            distribution[len(a&b&c)]+=1
    example=[]
    for e in d["examples"]:
        a,b,c=[set(e[k]) for k in ("route","opening","visitor")]
        assert [len(a),len(b),len(c)]==[m[k] for k in ("route","opening","visitor")]
        assert (len(a&b),len(a&c),len(b&c))==(p["route_opening"],p["route_visitor"],p["opening_visitor"])
        example.append(len(a&b&c))
    return dict(combinations=total,matching_pairwise=sum(distribution.values()),triple_distribution={str(k):v for k,v in sorted(distribution.items())},triple_bounds=[min(distribution),max(distribution)],example_triples=example,actual_joint=None)
if __name__=="__main__":
    d=json.loads(P.read_text(encoding="utf-8"));r=analyze(d);assert r==d["expected"],r
    print(r)
