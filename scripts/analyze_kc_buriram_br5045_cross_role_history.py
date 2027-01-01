import json,hashlib
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def load():return json.loads((ROOT/'02-Design-and-Architecture/pre_feasibility/kc_buriram_br5045_cross_role_history_fixture.json').read_text())
def run(f):
    b=(ROOT/f['prior_path']).read_bytes();assert hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()==f['prior_blob']
    old=json.loads(b);assert ['BR5045',10000000] in old['source64']['rows']
    a=f['records']
    return dict(rows=len(a),subject_code_count=len({r[1] for r in a}),reference_code_count=len({r[2] for r in a}),role_year_keys=len({(r[0],r[3]) for r in a}),selected_remainders=[x['heading']-sum(r[5] for r in a if r[0]==x['year'] and r[3]==x['role']) for x in f['sources']],planned_units=[r[4] for r in a])
if __name__=='__main__':
    f=load();r=run(f);assert r==f['expected'];print(r)
