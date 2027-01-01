import json,itertools
from fractions import Fraction
from pathlib import Path
P=Path(__file__).resolve().parents[1]/"02-Design-and-Architecture/pre_feasibility/kc_temporal_joint_overlap_bounds_fixture.json"
def analyze(d):
    n=d["slots"];m=d["marginals"]
    sets=[[set(x) for x in itertools.combinations(range(1,n+1),m[k])] for k in ("route","opening","visitor")]
    pair=[];triple=[]
    for a,b,c in itertools.product(*sets):
        pair.append(len(a&b));triple.append(len(a&b&c))
    p=Fraction(m["route"],n)*Fraction(m["opening"],n)*Fraction(m["visitor"],n)
    return dict(route_opening_bounds=[min(pair),max(pair)],triple_bounds=[min(triple),max(triple)],joint_combinations=len(triple),counts_possible=sorted(set(triple)),independence_fraction=str(p),independence_expected_count=str(n*p),example_joint=[len(set(e["route"])&set(e["opening"])&set(e["visitor"])) for e in d["examples"]],accepted_actual=None)
if __name__=="__main__":
    d=json.loads(P.read_text(encoding="utf-8"));r=analyze(d);assert r==d["expected"],r
    print(r)
