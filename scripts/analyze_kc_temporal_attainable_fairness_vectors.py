import json,itertools,collections
from fractions import Fraction
from pathlib import Path
P=Path(__file__).resolve().parents[1]/"02-Design-and-Architecture/pre_feasibility/kc_temporal_attainable_fairness_vectors_fixture.json"
def analyze(d):
    gs=[set(g) for g in d["groups"]]
    sets=[[set(x) for x in itertools.combinations(range(1,d["slots"]+1),m)] for m in d["marginals"]]
    vectors=collections.Counter()
    for a,b,c in itertools.product(*sets):
        if [len(a&b),len(a&c),len(b&c)]!=d["pairwise"] or len(a&b&c)!=d["known_triple"]:continue
        vectors[tuple(Fraction(len(a&b&c&g),len(g)) for g in gs)]+=1
    upper=tuple(max(v[i] for v in vectors) for i in range(len(gs)))
    return dict(matching_global=sum(vectors.values()),attainable_vectors={",".join(map(str,k)):v for k,v in sorted(vectors.items())},individual_upper=list(map(str,upper)),simultaneous_upper_attainable=upper in vectors,minimum_group_rates=list(map(str,sorted({min(v) for v in vectors}))),equal_group_rates=list(map(str,sorted({sum(v)/len(v) for v in vectors}))),pooled=str(Fraction(d["known_triple"],d["slots"])),actual=None)
if __name__=="__main__":
    d=json.loads(P.read_text(encoding="utf-8"));r=analyze(d);assert r==d["expected"],r
    print(r)
