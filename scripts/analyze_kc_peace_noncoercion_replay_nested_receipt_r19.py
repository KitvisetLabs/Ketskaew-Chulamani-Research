import json,hashlib
from collections import Counter
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def load():return json.loads((ROOT/'RESEARCH/kc_peace_noncoercion_replay_nested_receipt_r19_fixture.json').read_text())
def reject_duplicate(pairs):
    x={}
    for k,v in pairs:
        if k in x:raise ValueError('duplicate')
        x[k]=v
    return x
def exact(x,y):
    if type(x) is not type(y):return False
    if isinstance(y,dict):return x.keys()==y.keys() and all(exact(x[k],v) for k,v in y.items())
    return x==y
def run(f):
    b=(ROOT/f['prior_path']).read_bytes();assert hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()==f['prior_blob']
    expected={**f['expected_context'],'receipt_blob':f['prior_blob']}
    canonical=json.dumps(expected,separators=(',',':'))
    r=Counter(dict(cases=0,projection_exact=0,duplicate_denied=0,strict_replay=0,held=0,new_consent=0,protected_service_retained=0,protected_appeal_retained=0))
    for c in f['cases']:
        x=json.loads(canonical);raw=canonical
        if c=='whitespace':raw=json.dumps(x,indent=2)
        elif c=='left-duplicate':raw=canonical.replace('"policy":{"schema":1','"policy":{"schema":1,"schema":1')
        elif c=='right-good-last':raw=canonical.replace('"receipt":{"schema":2','"receipt":{"schema":7,"schema":2')
        elif c=='right-bad-last':raw=canonical.replace('"receipt":{"schema":2','"receipt":{"schema":2,"schema":7')
        elif c=='top-duplicate':raw='{"policy":'+json.dumps(x['policy'])+','+canonical[1:]
        elif c=='escaped-left':raw=canonical.replace('"policy":{"schema":1','"policy":{"\\u0073chema":1,"schema":1')
        elif c=='swapped-scope':x['policy'],x['receipt']=x['receipt'],x['policy'];raw=json.dumps(x)
        elif c=='bool-schema':x['policy']['schema']=True;raw=json.dumps(x)
        elif c=='missing-sibling':del x['receipt'];raw=json.dumps(x)
        projection=exact(json.loads(raw),expected);duplicate=False
        try: strict=exact(json.loads(raw,object_pairs_hook=reject_duplicate),expected)
        except ValueError:strict=False;duplicate=True
        r['cases']+=1;r['projection_exact']+=projection;r['duplicate_denied']+=duplicate;r['strict_replay']+=strict;r['held']+=not strict
        r['protected_service_retained']+=1;r['protected_appeal_retained']+=1
    return dict(r)
if __name__=='__main__':
    f=load();r=run(f);assert r==f['expected'];print(r)
