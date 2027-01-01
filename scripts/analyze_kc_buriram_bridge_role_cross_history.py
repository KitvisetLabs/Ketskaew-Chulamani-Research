import json,hashlib
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def load(): return json.loads((ROOT/'02-Design-and-Architecture/pre_feasibility/kc_buriram_bridge_role_cross_history_fixture.json').read_text())
def run(f):
    pins=[]
    for p in f['prior_pins']:
        b=(ROOT/p['path']).read_bytes(); assert hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()==p['blob']; pins.append(json.loads(b))
    assert ['BR4032','66','efficiency',15000000] in pins[0]['records']
    assert pins[0]['additional66']['planned_amount']==6000000
    assert ['BR4034',15000000] in pins[1]['source65']['rows']
    rows=f['rows']; bridge=f['bridge_parent']
    for c,y,r,n,a in rows:
        if r=='bridge widening': assert [c,n,a] in bridge['rows']
    return dict(selected_rows=len(rows),code_year_groups=len({(c,y) for c,y,r,n,a in rows}),code_year_role_groups=len({(c,y,r) for c,y,r,n,a in rows}),bridge_parent_residual=bridge['amount']-sum(a for c,n,a in bridge['rows']),bridge_units=sum(n for c,n,a in bridge['rows']),br4032_sameyear_role_rows=sum(c=='BR4032' and y==66 for c,y,r,n,a in rows))
if __name__=='__main__':
    f=load(); r=run(f); assert r==f['expected']; print(r)
