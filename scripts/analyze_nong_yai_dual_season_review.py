"""Synthetic counterexamples for two season constraints; no hydraulic sizing.
Context source: Na Phu SAO notice, 27 Nov 2026, all rights reserved.
https://www.tambolnaphu.go.th/index.php/news-agency-activities/925-390
"""
import json
from pathlib import Path
FILE=Path(__file__).resolve().parents[1]/'02-Design-and-Architecture/pre_feasibility/nong_yai_dual_season_review.json'
def deficits(dry_need,dry_available,wet_need,wet_available):
    if any(type(x) is not int or x<0 for x in (dry_need,dry_available,wet_need,wet_available)):
        return (None,None)
    return (max(0,dry_need-dry_available),max(0,wet_need-wet_available))
def evaluate():
    d=json.loads(FILE.read_text())
    assert d['source']['reported_moo']==[1,4,11,14,16]
    assert all(d[k] is None for k in ('actual_KC_parcel','actual_KC_withdrawal','actual_KC_drainage','actual_KC_approval'))
    return [(r[0],deficits(*r[1:5]),tuple(r[5:7])) for r in d['cases']]
if __name__=='__main__':
    for name,got,expected in evaluate():
        print(name,got)
        assert got==expected
