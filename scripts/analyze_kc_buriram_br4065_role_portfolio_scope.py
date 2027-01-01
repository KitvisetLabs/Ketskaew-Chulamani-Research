import json,hashlib
from fractions import Fraction
from collections import Counter
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def load():return json.loads((ROOT/'02-Design-and-Architecture/pre_feasibility/kc_buriram_br4065_role_portfolio_scope_fixture.json').read_text())
def run(f):
    b=(ROOT/f['prior_path']).read_bytes();assert hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()==f['prior_blob']
    u=Counter();totals=Counter();shares=[];same=set()
    for r in f['rows']:
        assert r['subject']=='BR4065' and r['reference']=='highway2120'
        u[r['unit']]+=r['quantity'];totals[r['portfolio']]+=r['budget_thb'];shares.append(str(Fraction(r['budget_thb'],r['parent_thb'])))
        if r['budget_thb']==10000000:same.add(r['role'])
    assert f['owner_site']['wgs84_lat']==15.6882795 and f['owner_site']['wgs84_lon']==102.9898702
    return dict(rows=len(f['rows']),places=u['place'],routes=u['route'],rural_nominal=totals['rural-roads'],agriculture_nominal=totals['agricultural-development'],shares=shares,same_amount_distinct_roles=len(same))
if __name__=='__main__':
    f=load();r=run(f);assert r==f['expected'];print(r)
