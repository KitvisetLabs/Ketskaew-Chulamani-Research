"""Actual Na Phu municipal notice distinctions, 22 Oct and 24 Dec 2026.
https://www.tambolnaphu.go.th/attachments/article/902/f5.pdf
https://www.tambolnaphu.go.th/index.php/news-agency-activities/975-411
No physical verification, hydraulic calculation or price extrapolation.
"""
import json
from pathlib import Path
from datetime import date
FILE=Path(__file__).resolve().parents[1]/'02-Design-and-Architecture/pre_feasibility/na_phu_water_action_review.json'
def load():
    d=json.loads(FILE.read_text())
    assert all(d[k] is None for k in ('actual_flow','actual_water_quality','actual_KC_connection','actual_KC_water_right','actual_KC_cost'))
    return d
def summarize(d):
    a,b=d['records']
    if a['id']==b['id'] or a['type']!='winning_bid_notice' or b['type']!='reported_activity':
        raise ValueError('scope/evidence type conflation')
    if any(r['actual_completion'] is not None or r['actual_payment'] is not None for r in (a,b)):
        raise ValueError('unsupported stage claim')
    if d['same_project_verified'] is not False or b['amount_thb'] is not None:
        raise ValueError('unsupported linkage/cost inference')
    return {'shared_villages':sorted(set(a['villages'])&set(b['villages'])),
            'other_activity_villages':sorted(set(b['villages'])-set(a['villages'])),
            'calendar_days_between_notices':(date.fromisoformat(b['date'])-date.fromisoformat(a['date'])).days,
            'amount_award_only':a['amount_thb']}
if __name__=='__main__': print(summarize(load()))
