import json,hashlib
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def load():return json.loads((ROOT/'02-Design-and-Architecture/pre_feasibility/kc_buriram_br5053_role_history_fixture.json').read_text())
def run(f):
    pins=[]
    for p in f['prior_pins']:
        b=(ROOT/p['path']).read_bytes(); assert hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()==p['blob']; pins.append(json.loads(b))
    assert ['BR5053',9000000] in pins[0]['source64']['rows']
    assert ['BR5053',9500000] in pins[1]['source64']['rows']
    assert ['BR5053',1,5000000] in pins[2]['source64']['rows']
    a=f['records']
    return dict(rows=len(a),years=len({y for y,r,n,m in a}),year_roles=len({(y,r) for y,r,n,m in a}),selected_nominal_by_year=[sum(m for y,r,n,m in a if y==yr) for yr in ('64','66')],selected_units_by_year=[sum(n for y,r,n,m in a if y==yr) for yr in ('64','66')])
if __name__=='__main__':
    f=load(); r=run(f); assert r==f['expected']; print(r)
