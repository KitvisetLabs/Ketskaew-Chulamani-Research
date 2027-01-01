import json,hashlib
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def load():return json.loads((ROOT/'02-Design-and-Architecture/pre_feasibility/kc_buriram_cross_role_code_history_fixture.json').read_text())
def run(f):
    sources={}
    for p in f['pins']:
        b=(ROOT/p['path']).read_bytes(); assert hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()==p['blob']
        sources[p['role']]=json.loads(b)
    records=f['records']
    for code,year,role,amount in records:
        assert [code,amount] in sources[role]['source'+year]['rows']
    return dict(pinned_records=len(records),code_amount_groups=len({(c,a) for c,y,r,a in records}),code_year_role_groups=len({(c,y,r) for c,y,r,a in records}),br4032_roles=len({r for c,y,r,a in records if c=='BR4032'}),br4023_roles=len({r for c,y,r,a in records if c=='BR4023'}))
if __name__=='__main__':
    f=load(); r=run(f); assert r==f['expected']; print(r)
