import json,hashlib
from fractions import Fraction
from collections import Counter
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def load():return json.loads((ROOT/'02-Design-and-Architecture/pre_feasibility/kc_buriram_br3008_role_portfolio_scope_fixture.json').read_text())
def run(f):
    b=(ROOT/f['prior_path']).read_bytes();assert hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()==f['prior_blob']
    y=Counter();a=Counter();u=Counter();shares=[];same=set()
    for r in f['rows']:
        assert r['subject']=='BR3008' and r['reference']=='highway219'
        (y if r['portfolio']=='rural-roads' else a)[str(r['fy'])]+=r['budget_thb'];u[r['unit']]+=r['quantity']
        if r['fy']==66 and r['budget_thb']==13000000:same.add(r['role'])
        if r['parent_thb'] is not None:shares.append(str(Fraction(r['budget_thb'],r['parent_thb'])))
    assert f['owner_site']['wgs84_lat']==15.6882795 and f['owner_site']['wgs84_lon']==102.9898702
    return dict(rows=len(f['rows']),places=u['place'],routes=u['route'],rural_road_years=dict(y),agriculture_years=dict(a),same_amount_different_role=len(same),known_shares=shares)
if __name__=='__main__':
    f=load();r=run(f);assert r==f['expected'];print(r)
