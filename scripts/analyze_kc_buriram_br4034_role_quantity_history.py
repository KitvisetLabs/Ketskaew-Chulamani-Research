import json,hashlib
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def load():return json.loads((ROOT/'02-Design-and-Architecture/pre_feasibility/kc_buriram_br4034_role_quantity_history_fixture.json').read_text())
def run(f):
    pins=[]
    for p in f['prior_pins']:
        b=(ROOT/p['path']).read_bytes(); assert hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()==p['blob']; pins.append(json.loads(b))
    assert ['BR4034',15000000] in pins[0]['source65']['rows']
    assert ['BR4034',4,21000000] in pins[1]['source66']['rows']
    a=f['records']
    return dict(rows=len(a),year_keys=len({y for y,r,n,m in a}),year_role_keys=len({(y,r) for y,r,n,m in a}),fy65_selected_amount=sum(m for y,r,n,m in a if y=='65'),fy66_selected_amount=sum(m for y,r,n,m in a if y=='66'),planned_units=[n for y,r,n,m in a],fy65_selected_units=sum(n for y,r,n,m in a if y=='65'),fy66_selected_units=sum(n for y,r,n,m in a if y=='66'))
if __name__=='__main__':
    f=load(); r=run(f); assert r==f['expected']; print(r)
