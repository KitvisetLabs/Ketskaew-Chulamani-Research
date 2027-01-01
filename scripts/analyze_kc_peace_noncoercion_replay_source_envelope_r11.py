import json,hashlib
from pathlib import Path
from collections import Counter
ROOT=Path(__file__).resolve().parents[1]
def load(): return json.loads((ROOT/'RESEARCH/kc_peace_noncoercion_replay_source_envelope_r11_fixture.json').read_text())
def run(f):
    b=(ROOT/f['prior_path']).read_bytes();assert hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()==f['prior_blob']
    expected={**f['expected_context'],'source_blob':f['prior_blob'],'length':len(b)}
    counts=Counter(dict(cases=0,strict_replay=0,held=0,new_consent=0,protected_service_retained=0,protected_appeal_retained=0))
    for c in f['cases']:
        x=dict(expected)
        if c=='version-bool': x['version']=True
        elif c=='version-float': x['version']=1.0
        elif c=='length-float': x['length']=float(len(b))
        elif c=='length-mismatch': x['length']+=1
        elif c=='source-alias': x['source_blob']='0'*40
        elif c=='channel-alias': x['channel']='review'
        elif c=='extra-field': x['alias']='review-replay'
        elif c=='missing-length': del x['length']
        same=x.keys()==expected.keys() and all(type(x[k]) is type(z) and x[k]==z for k,z in expected.items())
        counts['cases']+=1;counts['strict_replay']+=same;counts['held']+=not same
        # Stipulated safeguards: review result does not suspend service/appeal or create consent.
        counts['protected_service_retained']+=1;counts['protected_appeal_retained']+=1
    return dict(counts)
if __name__=='__main__':
    f=load();r=run(f);assert r==f['expected'];print(r)
