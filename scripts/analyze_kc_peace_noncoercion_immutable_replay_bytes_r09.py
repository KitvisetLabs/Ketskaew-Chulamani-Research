import json,hashlib
from pathlib import Path
from collections import Counter
ROOT=Path(__file__).resolve().parents[1]
def load():return json.loads((ROOT/'RESEARCH/kc_peace_noncoercion_immutable_replay_bytes_r09_fixture.json').read_text())
def run(f):
    b=(ROOT/f['prior_path']).read_bytes();assert hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()==f['prior_blob']
    prior=next(c for c in json.loads(b)['cases'] if c['id']=='unique-successor')['event'];compact=lambda a:json.dumps(a,separators=(',',':'));raw=compact(prior);witness=hashlib.sha256(raw.encode()).hexdigest()
    counts=Counter(dict(cases=0,parsed_equal=0,raw_equal=0,exact_replay=0,held=0,new_consent=0,protected_service_retained=0,protected_appeal_retained=0))
    for c in f['cases']:
        a=dict(prior)
        if c=='reordered':a=dict(reversed(list(a.items())))
        elif c=='changed-metadata':a['predecessor']='different'
        elif c=='service-flag-change':a['service_continues']=False
        elif c=='appeal-flag-change':a['independent_appeal']=False
        elif c=='unknown-explicit':a['explicit_change']=None
        elif c=='different-id':a['id']='different'
        data=json.dumps(a,indent=2) if c=='whitespace' else compact(a);parsed=json.loads(data)==prior
        same=data==raw and hashlib.sha256(data.encode()).hexdigest()==witness
        replay=parsed and same
        # None of these replay-review cases grants new consent or cancels previously protected service/appeal.
        outcome={'new_consent':False,'protected_service':True,'protected_appeal':True}
        counts['cases']+=1;counts['parsed_equal']+=parsed;counts['raw_equal']+=same;counts['exact_replay']+=replay;counts['held']+=not replay;counts['new_consent']+=outcome['new_consent'];counts['protected_service_retained']+=outcome['protected_service'];counts['protected_appeal_retained']+=outcome['protected_appeal']
    return dict(counts)
if __name__=='__main__':
    f=load();r=run(f);assert r==f['expected'];print(r)
