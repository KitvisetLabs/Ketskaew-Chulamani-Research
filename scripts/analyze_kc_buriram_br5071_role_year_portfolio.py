import json,hashlib
from fractions import Fraction
from collections import Counter
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def load():return json.loads((ROOT/'02-Design-and-Architecture/pre_feasibility/kc_buriram_br5071_role_year_portfolio_fixture.json').read_text())
def run(f):
    b=(ROOT/f['prior_path']).read_bytes();assert hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()==f['prior_blob']
    u=Counter();rural=Counter();agr=0;shares=[];risk={}
    for r in f['rows']:
        assert r['subject']=='BR5071' and r['reference']=='NM3037'
        u[r['unit']]+=r['quantity'];share=Fraction(r['budget_thb'],r['parent_thb']);shares.append(str(share))
        if r['portfolio']=='rural-roads':rural[str(r['fy'])]+=r['budget_thb']
        else:agr+=r['budget_thb']
        if r['role']=='risk':risk[r['fy']]=(r['budget_thb'],share)
    assert f['owner_site']['wgs84_lat']==15.6882795 and f['owner_site']['wgs84_lon']==102.9898702
    return dict(rows=len(f['rows']),places=u['place'],routes=u['route'],rural_years=dict(rural),agriculture_66=agr,shares=shares,risk_nominal_ratio=str(Fraction(risk[66][0],risk[65][0])),risk_share_ratio=str(risk[66][1]/risk[65][1]))
if __name__=='__main__':
    f=load();r=run(f);assert r==f['expected'];print(r)
