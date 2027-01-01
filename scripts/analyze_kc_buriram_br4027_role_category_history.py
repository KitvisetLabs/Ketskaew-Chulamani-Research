import json,hashlib
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def load():return json.loads((ROOT/'02-Design-and-Architecture/pre_feasibility/kc_buriram_br4027_role_category_history_fixture.json').read_text())
def run(f):
    b=(ROOT/f['prior_path']).read_bytes();assert hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()==f['prior_blob']
    old=json.loads(b);assert any(r['road']=='BR.4027' and r['quantity_place']==1 and r['budget_thb']==20000000 for r in old['rows'])
    a=f['records']
    return dict(rows=len(a),role_year_keys=len({(y,r) for y,r,n,v in a}),year_keys=len({y for y,r,n,v in a}),selected_remainders=[s['heading']-sum(v for y,r,n,v in a if y==s['year'] and r==s['role']) for s in f['sources']],selected_nominal_by_year=[sum(v for y,r,n,v in a if y==yr) for yr in ('64','65','66')])
if __name__=='__main__':
    f=load();r=run(f);assert r==f['expected'];print(r)
