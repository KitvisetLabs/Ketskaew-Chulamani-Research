"""Abstract route connectivity review only; never accessibility, fire or legal certification."""
import json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def missing(nodes,start,targets,edges):
    nodes=set(nodes)
    if start not in nodes or not set(targets)<=nodes:raise ValueError('unknown node')
    reach={start}
    for a,b,m in edges:
        if a not in nodes or b not in nodes or (m is not True and m is not False and m is not None):
            raise ValueError('unknown edge or flag')
    changed=True
    while changed:
        before=len(reach)
        for a,b,m in edges:
            if m is True and a in reach:reach.add(b)
        changed=len(reach)>before
    return sorted(set(targets)-reach)
def analyze(d):
    if d['actual_site'] is not None or d['actual_plan'] is not None or d['actual_applicable_rules_confirmed']:
        raise ValueError('actual applicability not established')
    if len(d['requirements'])!=6 or any(r['approved'] or r['actual_evidence'] is not None for r in d['requirements']):
        raise ValueError('actual requirement evidence not established')
    s=d['scenario'];result={}
    for c in s['cases']:
        x=missing(s['nodes'],s['start'],s['targets'],c['edges'])
        if x!=c['expected']:raise ValueError('toy graph mismatch')
        result[c['id']]=x
    return {'toy_unreachable_targets':result,'actual_accessibility_approved':False,'construction_approved':False}
if __name__=='__main__':
    b=ROOT/'02-Design-and-Architecture/pre_feasibility'
    print(json.dumps(analyze(json.loads((b/'access_evidence_screen.json').read_text())),indent=2))
