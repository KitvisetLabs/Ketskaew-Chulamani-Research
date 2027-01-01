import json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def load():
    return json.loads((ROOT/'02-Design-and-Architecture/pre_feasibility/kc_buriram_geometry_role_history_fixture.json').read_text())
def run(f):
    a,b,c=[f['source'+y] for y in ('64','65','66')]
    codes=[{r[0] for r in s['rows']} for s in (a,b,c)]
    n=[len(s['rows']) for s in (a,b,c)]
    return dict(residuals=[s['heading']-sum(r[1] for r in s['rows']) for s in (a,b,c)],rows=n,planned_units=n,common64_65=sorted(codes[0]&codes[1]),common64_66=sorted(codes[0]&codes[2]),common65_66=sorted(codes[1]&codes[2]),equal65_66_heading=b['heading']==c['heading'])
if __name__=='__main__':
    f=load(); r=run(f); assert r==f['expected']; print(r)
