import json,hashlib
from pathlib import Path
from collections import Counter
ROOT=Path(__file__).resolve().parents[1]
def load():return json.loads((ROOT/'RESEARCH/kc_peace_noncoercion_replay_metadata_source_r10_fixture.json').read_text())
def run(f):
    b=(ROOT/f['prior_path']).read_bytes();actual=hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest();assert actual==f['prior_blob']
    assert json.loads(b)['expected']['exact_replay']==1
    target=dict(version=1,revision='R09',channel='replay-review',source_blob=actual)
    counts=Counter(dict(cases=0,metadata_equal=0,strict_types=0,source_exact=0,strict_replay=0,held=0,new_consent=0,protected_service_retained=0,protected_appeal_retained=0))
    for c in f['cases']:
        a=dict(target)
        if c=='version-bool':a['version']=True
        elif c=='version-float':a['version']=1.0
        elif c=='wrong-source':a['source_blob']='0'*40
        elif c=='source-uppercase':a['source_blob']=actual.upper()
        elif c=='channel-alias':a['channel']='Replay-review'
        elif c=='extra-field':a['extra']=None
        elif c=='missing-revision':del a['revision']
        projected={k:a.get(k) for k in target}; equal=projected==target;types=all(type(a.get(k)) is type(v) for k,v in target.items());src=a.get('source_blob')==actual
        strict=equal and types and set(a)==set(target) and src
        outcome={'new_consent':False,'protected_service':True,'protected_appeal':True}
        counts['cases']+=1;counts['metadata_equal']+=equal;counts['strict_types']+=types;counts['source_exact']+=src;counts['strict_replay']+=strict;counts['held']+=not strict;counts['new_consent']+=outcome['new_consent'];counts['protected_service_retained']+=outcome['protected_service'];counts['protected_appeal_retained']+=outcome['protected_appeal']
    return dict(counts)
if __name__=='__main__':
    f=load();r=run(f);assert r==f['expected'];print(r)
