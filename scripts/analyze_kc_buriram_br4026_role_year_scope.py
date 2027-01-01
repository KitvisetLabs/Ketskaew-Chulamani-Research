import json,hashlib
from fractions import Fraction
from collections import Counter
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def load():return json.loads((ROOT/'02-Design-and-Architecture/pre_feasibility/kc_buriram_br4026_role_year_scope_fixture.json').read_text())
def run(f):
    b=(ROOT/f['prior_path']).read_bytes();assert hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()==f['prior_blob']
    y=Counter();u=Counter();shares=[];district=set();risk={}
    for r in f['rows']:
        assert r['subject']=='BR4026' and r['reference']=='highway2074'
        y[str(r['fy'])]+=r['budget_thb'];u[r['unit']]+=r['quantity'];share=Fraction(r['budget_thb'],r['parent_thb']);shares.append(str(share));district.add(r['district_label'])
        if r['role']=='risk':risk[r['fy']]=(r['budget_thb'],share)
    assert f['owner_site']['wgs84_lat']==15.6882795 and f['owner_site']['wgs84_lon']==102.9898702
    return dict(rows=len(f['rows']),places=u['place'],km=u['km'],years=dict(y),shares=shares,district_qualifiers=len(district),risk_nominal_ratio=str(Fraction(risk[66][0],risk[65][0])),risk_share_ratio=str(risk[66][1]/risk[65][1]))
if __name__=='__main__':
    f=load();r=run(f);assert r==f['expected'];print(r)
