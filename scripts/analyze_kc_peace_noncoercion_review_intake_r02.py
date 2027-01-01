import json,hashlib
from pathlib import Path
from collections import Counter
ROOT=Path(__file__).resolve().parents[1]
def load():return json.loads((ROOT/'RESEARCH/kc_peace_noncoercion_review_intake_r02_fixture.json').read_text())
def run(f):
    b=(ROOT/f['prior_path']).read_bytes();assert hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()==f['prior_blob']
    assert json.loads(b)['expected']['strict']==1
    counts=Counter(dict(cases=0,review_equal_known=0,independent_known=0,confidential_known=0,unconflicted=0,not_sole_challenged=0,strict=0))
    def exact_bool(a,v):return type(a) is list and len(a)==3 and all(x is v for x in a)
    for c in f['cases']:
        days=c.get('review_days');review=type(days) is list and len(days)==3 and all(type(x) is int and x==days[0] for x in days)
        ind=exact_bool(c.get('reviewer_independent'),True); conf=exact_bool(c.get('intake_confidential'),True); unc=exact_bool(c.get('reviewer_conflicted'),False); sole=exact_bool(c.get('sole_challenged_reviewer'),False)
        counts['cases']+=1;counts['review_equal_known']+=review;counts['independent_known']+=ind;counts['confidential_known']+=conf;counts['unconflicted']+=unc;counts['not_sole_challenged']+=sole;counts['strict']+=review and ind and conf and unc and sole
    return dict(counts)
if __name__=='__main__':
    f=load();r=run(f);assert r==f['expected'];print(r)
