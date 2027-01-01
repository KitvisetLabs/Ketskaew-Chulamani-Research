"""Owner plan LM-002 C28 pp407–412; no actual measurement or authorization.
https://github.com/KitvisetLabs/Love-Money-AI-GPTs/blob/1c3e206abc5d7836815985366c5b81ebe188899c/datasets/drive-import/records/finance/LM-002-chulamani-financial-plan.jsonl
Source-specific rights; original local review markers only.
"""
import json
from pathlib import Path
FILE=Path(__file__).resolve().parents[1]/'02-Design-and-Architecture/pre_feasibility/lm002_c28_readiness_crosswalk.json'
def classify(peace,site,safety,qualified_review):
    if safety is False: return 'stop'
    if any(v is not True for v in (peace,site,safety,qualified_review)): return 'hold'
    return 'review-candidate'
def evaluate():
    d=json.loads(FILE.read_text())
    assert len(d['fields'])==8 and all(row[2] is None for row in d['fields'])
    assert all(d[k] is None for k in ('actual_approver','actual_KC_parcel','actual_KC_construction_permission','actual_KC_capex'))
    return [(r[0],classify(*r[1:-1]),r[-1]) for r in d['synthetic_cases']]
if __name__=='__main__':
    for name,got,expected in evaluate():
        print(name,got)
        assert got==expected
