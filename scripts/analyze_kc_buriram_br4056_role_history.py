import json,hashlib
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def load():return json.loads((ROOT/'02-Design-and-Architecture/pre_feasibility/kc_buriram_br4056_role_history_fixture.json').read_text())
def run(f):
    pins=[]
    for p in f['prior_pins']:
        b=(ROOT/p['path']).read_bytes(); assert hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()==p['blob']; pins.append(json.loads(b))
    assert ['BR4056',21000000] in pins[0]['source65']['rows']
    assert ['BR4056',1,4000000] in pins[1]['source65']['rows']
    rows=f['records']
    return dict(rows=len(rows),code_year_keys=len({y for y,r,n,a in rows}),year_role_keys=len({(y,r) for y,r,n,a in rows}),fy65_selected_amount=sum(a for y,r,n,a in rows if y=='65'),fy66_selected_amount=sum(a for y,r,n,a in rows if y=='66'),units=[n for y,r,n,a in rows])
if __name__=='__main__':
    f=load(); r=run(f); assert r==f['expected']; print(r)
