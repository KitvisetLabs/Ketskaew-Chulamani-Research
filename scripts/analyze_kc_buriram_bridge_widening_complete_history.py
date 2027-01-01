import json,hashlib
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def load(): return json.loads((ROOT/'02-Design-and-Architecture/pre_feasibility/kc_buriram_bridge_widening_complete_history_fixture.json').read_text())
def run(f):
    b=(ROOT/f['prior_path']).read_bytes(); assert hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()==f['prior_blob']
    old=json.loads(b)
    a,c,d=[f['source'+y] for y in ('64','65','66')]; all_rows=[a,c,d]
    assert d['rows']==old['bridge_parent']['rows']
    selected=[[code,n,m] for code,y,r,n,m in old['rows'] if y==66 and r=='bridge widening']
    assert all(row in d['rows'] for row in selected)
    codes=[{r[0] for r in x['rows']} for x in all_rows]
    return dict(residuals=[x['heading']-sum(m for _,n,m in x['rows']) for x in all_rows],rows=[len(x['rows']) for x in all_rows],units=[sum(n for _,n,m in x['rows']) for x in all_rows],selected66_rows=len(selected),selected66_units=sum(n for _,n,m in selected),selected66_residual=d['heading']-sum(m for _,n,m in selected),selected66_unit_gap=sum(n for _,n,m in d['rows'])-sum(n for _,n,m in selected),common65_66=sorted(codes[1]&codes[2]),common64_65=sorted(codes[0]&codes[1]),common64_66=sorted(codes[0]&codes[2]))
if __name__=='__main__':
    f=load(); r=run(f); assert r==f['expected']; print(r)
