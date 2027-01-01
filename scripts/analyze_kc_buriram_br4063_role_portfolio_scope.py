import json,hashlib
from fractions import Fraction
from collections import Counter
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def load():return json.loads((ROOT/'02-Design-and-Architecture/pre_feasibility/kc_buriram_br4063_role_portfolio_scope_fixture.json').read_text())
def run(f):
    b=(ROOT/f['prior_path']).read_bytes();assert hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()==f['prior_blob']
    units=Counter();shares=[];res=[]
    for r in f['rows']:
        assert r['subject']=='BR4063' and r['reference']=='highway2120'
        units[r['unit']]+=r['quantity'];shares.append(str(Fraction(r['budget_thb'],r['parent_thb'])));res.append(r['parent_thb']-r['budget_thb'])
    assert f['owner_site']['wgs84_lat']==15.6882795 and f['owner_site']['wgs84_lon']==102.9898702
    return dict(rows=len(f['rows']),places=units['place'],routes=units['route'],shares=shares,parent_residuals=res)
if __name__=='__main__':
    f=load();r=run(f);assert r==f['expected'];print(r)
