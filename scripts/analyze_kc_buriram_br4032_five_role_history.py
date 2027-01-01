import json,hashlib
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def load():return json.loads((ROOT/'02-Design-and-Architecture/pre_feasibility/kc_buriram_br4032_five_role_history_fixture.json').read_text())
def run(f):
    pins=[]
    for p in f['prior_pins']:
        b=(ROOT/p['path']).read_bytes(); assert hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()==p['blob']; pins.append(json.loads(b))
    a=f['records']
    for y,r,n,m in a:
        if r in ('geometry','community','efficiency'): assert ['BR4032',y,r,m] in pins[0]['records']
        if r=='bridge widening': assert ['BR4032',int(y),r,n,m] in pins[1]['rows']
    return dict(rows=len(a),year_keys=len({y for y,r,n,m in a}),year_role_keys=len({(y,r) for y,r,n,m in a}),selected_nominal_by_year=[sum(m for y,r,n,m in a if y==yr) for yr in ('64','65','66')],selected_units_by_year=[sum(n for y,r,n,m in a if y==yr) for yr in ('64','65','66')])
if __name__=='__main__':
    f=load(); r=run(f); assert r==f['expected']; print(r)
