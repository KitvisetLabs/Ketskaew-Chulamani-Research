"""Summarize published wind-tunnel context; no ventilation model or sizing."""
import json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def normalized(reference, reduction_pct):
    if type(reference) not in (int,float) or type(reduction_pct) not in (int,float) or reference<=0 or not 0<=reduction_pct<=100:
        raise ValueError('invalid index')
    return reference*(100-reduction_pct)/100
def analyze(d):
    if any(v is not None for v in d['actual'].values()):raise ValueError('site evidence absent')
    obs=d['published_observations']; m=obs['experimental_method']; s=obs['surroundings']
    if m['inlet_measurement_points']!=6 or m['outlet_measurement_points']!=6:raise ValueError('source context mismatch')
    r=d['reference_arithmetic']
    a=normalized(r['index_without_surroundings'],s['inline_reported_max_reduction_pct'])
    b=normalized(r['index_without_surroundings'],s['staggered_reported_max_reduction_pct'])
    if (a,b)!=(r['expected_index_inline_at_reported_max'],r['expected_index_staggered_at_reported_max']):raise ValueError('index mismatch')
    return {'study_measurement_points':m['inlet_measurement_points']+m['outlet_measurement_points'],
            'normalized_reported_max_reduction_indices':[a,b],
            'actual_site_airflow':None,'design_approved':False}
if __name__=='__main__':
    b=ROOT/'02-Design-and-Architecture/pre_feasibility'
    print(json.dumps(analyze(json.loads((b/'windcatcher_literature_reference.json').read_text())),indent=2))
