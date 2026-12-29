"""Two historical road awards (Na Phu SAO), factual data not price recommendation.
https://www.tambolnaphu.go.th/attachments/article/112/f1.pdf
https://www.tambolnaphu.go.th/attachments/article/260/f2.pdf
"""
import json
from pathlib import Path
from decimal import Decimal
FILE=Path(__file__).resolve().parents[1]/'02-Design-and-Architecture/pre_feasibility/na_phu_road_award_compare.json'
def load(): return json.loads(FILE.read_text())
def summarize(d):
    if any(d[k] is not None for k in ('actual_local_price_trend','actual_KC_access','actual_KC_road_cost','actual_as_built','actual_BQ')):
        raise ValueError('unsupported extrapolation')
    result=[]
    for r in d['records']:
        w,l,t,area,shoulder,award=map(Decimal,[r[k] for k in ('width_m','length_m','thickness_m','minimum_m2','shoulder_each_m','award_thb')])
        if w*l!=area: raise ValueError('nominal geometry mismatch')
        row={'area':area,'volume':area*t,'shoulder_area':2*shoulder*l,'composite_per_min_m2':(award/area).quantize(Decimal('0.01'))}
        if r['reported_budget_difference_thb'] is not None:
            diff=Decimal(r['reported_budget_difference_thb'])
            budget=award+diff
            rate=(100*diff/budget).quantize(Decimal('0.01'))
            if rate!=Decimal(r['reported_discount_pct']): raise ValueError('rate mismatch')
            row.update(inferred_budget=budget,rate=rate)
        result.append(row)
    return result
if __name__=='__main__':
    for row in summarize(load()): print(row)
