import json,hashlib
from fractions import Fraction
from collections import Counter
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def load():return json.loads((ROOT/'02-Design-and-Architecture/pre_feasibility/kc_buriram_br4010_role_portfolio_scope_fixture.json').read_text())
def run(f):
    b=(ROOT/f['prior_path']).read_bytes();assert hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()==f['prior_blob']
    y=Counter();u=Counter();shares=[];same=set();agr=0
    for r in f['rows']:
        assert r['subject']=='BR4010' and r['reference']=='highway2445'
        u[r['unit']]+=r['quantity'];shares.append(str(Fraction(r['budget_thb'],r['parent_thb'])))
        if r['portfolio']=='rural-roads':y[str(r['fy'])]+=r['budget_thb']
        else:agr+=r['budget_thb']
        if r['fy']==64 and r['budget_thb']==15000000:same.add(r['role'])
    assert f['owner_site']['wgs84_lat']==15.6882795 and f['owner_site']['wgs84_lon']==102.9898702
    return dict(rows=len(f['rows']),places=u['place'],routes=u['route'],rural_years=dict(y),agriculture_66=agr,shares=shares,equal_fy64_roles=len(same))
if __name__=='__main__':
    f=load();r=run(f);assert r==f['expected'];print(r)
