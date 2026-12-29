"""Na Phu SAO lighting award & reported maintenance (rights reserved).
https://www.tambolnaphu.go.th/attachments/article/389/f4.pdf
https://www.tambolnaphu.go.th/index.php/news-agency-activities/982-415
No failure rate, design recommendation or actual KC asset link.
"""
import json
from decimal import Decimal
from pathlib import Path
from datetime import date
FILE=Path(__file__).resolve().parents[1]/'02-Design-and-Architecture/pre_feasibility/na_phu_lighting_lifecycle_review.json'
def load(): return json.loads(FILE.read_text())
def summarize(d):
    if any(d[k] is not None for k in ('actual_asset_link','actual_installed_count','actual_maintenance_cost','actual_failure_rate','actual_KC_lighting','actual_KC_cost')):
        raise ValueError('unsupported asset, performance or KC claim')
    a,b=d['source_award'],d['source_maintenance']
    if a['quantity']<=0 or a['winning_thb']!=min(a['bids_thb']) or a['reference_price_thb']!=a['budget_thb']:
        raise ValueError('source fields inconsistent')
    points={x['moo'] for x in b['points']}
    return {'average_composite_award_per_specified_set_thb':(Decimal(a['winning_thb'])/a['quantity']).quantize(Decimal('0.01')),
            'budget_minus_award_thb':a['budget_thb']-a['winning_thb'],
            'reported_points':sum(x['reported_count'] for x in b['points']),
            'shared_moo':sorted(points&set(a['villages'])),
            'other_moo':sorted(points-set(a['villages'])),
            'calendar_days_between_notices':(date.fromisoformat(b['date'])-date.fromisoformat(a['date'])).days}
if __name__=='__main__': print(summarize(load()))
