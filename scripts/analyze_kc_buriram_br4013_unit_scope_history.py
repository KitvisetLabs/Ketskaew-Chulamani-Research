import json,hashlib
from pathlib import Path
from decimal import Decimal
ROOT=Path(__file__).resolve().parents[1]
def load():return json.loads((ROOT/'02-Design-and-Architecture/pre_feasibility/kc_buriram_br4013_unit_scope_history_fixture.json').read_text())
def run(f):
    b=(ROOT/f['prior_path']).read_bytes(); assert hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()==f['prior_blob']
    assert ['BR4013',1,6000000] in json.loads(b)['source64']['rows']
    a=f['records']; units={u:str(sum(Decimal(n) for y,r,c,n,m in a if c==u)) for u in {'planned place','km'}}
    return dict(rows=len(a),year_role_keys=len({(y,r) for y,r,u,n,m in a}),year_keys=len({y for y,r,u,n,m in a}),units_by_class=units,mixed_denominator='hold' if len(units)>1 else 'single',selected_nominal_by_year=[sum(m for y,r,u,n,m in a if y==yr) for yr in ('64','65','66')])
if __name__=='__main__':
    f=load(); r=run(f); assert r==f['expected']; print(r)
