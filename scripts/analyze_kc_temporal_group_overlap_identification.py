import json,itertools,collections
from pathlib import Path
P=Path(__file__).resolve().parents[1]/"02-Design-and-Architecture/pre_feasibility/kc_temporal_group_overlap_identification_fixture.json"
def analyze(d):
    gs=[set(g) for g in d["groups"]];p=d["pairwise"]
    sets=[[set(x) for x in itertools.combinations(range(1,d["slots"]+1),m)] for m in d["marginals"]]
    total=0;triple=collections.Counter();group_marg=collections.Counter()
    for a,b,c in itertools.product(*sets):
        if [len(a&b),len(a&c),len(b&c)]!=p:continue
        total+=1
        joint=a&b&c
        key=",".join(str(len(joint&g)) for g in gs)
        if len(joint)==d["known_triple"]:triple[key]+=1
        if [len(x&gs[0]) for x in (a,b,c)]==d["group1_marginals"]:group_marg[key]+=1
    return dict(global_pairwise_matches=total,known_triple_matches=sum(triple.values()),known_triple_group_counts=dict(sorted(triple.items())),specified_group_marginal_matches=sum(group_marg.values()),specified_group_marginal_joint_counts=dict(sorted(group_marg.items())),actual=None)
if __name__=="__main__":
    d=json.loads(P.read_text(encoding="utf-8"));r=analyze(d);assert r==d["expected"],r
    print(r)
