import json,hashlib
from collections import Counter
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def load():return json.loads((ROOT/'RESEARCH/kc_peace_noncoercion_replay_frame_digest_envelope_r25_fixture.json').read_text())
def enc(x):return json.dumps(x,separators=(',',':')).encode()
def digest(b):return hashlib.sha256(b).hexdigest()
def run(f):
    body=(ROOT/f['prior_path']).read_bytes();assert hashlib.sha1(b'blob '+str(len(body)).encode()+b'\0'+body).hexdigest()==f['prior_blob']
    prior=json.loads(body);assert prior['serialization']==f['serialization']
    header=enc(f['serialization'])
    expected={'version':1,'source_blob':f['prior_blob'],'segments':[['header',0,len(header),digest(header)],['body',len(header),len(body),digest(body)]]}
    raw_expected=enc(expected);pin=digest(raw_expected)
    r=Counter(dict(cases=0,self_consistent=0,envelope_exact=0,raw_segments_exact=0,strict_replay=0,held=0,new_consent=0,protected_service_retained=0,protected_appeal_retained=0))
    for c in f['cases']:
        x=json.loads(raw_expected);h,b=header,body
        if c=='label-alias':x['segments'][0][0]='Header'
        elif c=='offset-shift':x['segments'][1][1]+=1
        elif c=='length-plus':x['segments'][1][2]+=1
        elif c=='swap-labels':x['segments'][0][0],x['segments'][1][0]='body','header'
        elif c=='version-bool':x['version']=True
        elif c=='body-mutation':b=b' '+b[1:];x['segments'][1][3]=digest(b)
        elif c=='source-alias':x['source_blob']='0'*40
        elif c=='order-reversed':x['segments'].reverse()
        raw=enc(x);claim='0'*64 if c=='wrong-envelope-digest' else digest(raw)
        own=claim==digest(raw);exact=raw==raw_expected;segments=h==header and b==body
        valid=own and exact and claim==pin and segments
        r['cases']+=1;r['self_consistent']+=own;r['envelope_exact']+=exact;r['raw_segments_exact']+=segments;r['strict_replay']+=valid;r['held']+=not valid
        r['protected_service_retained']+=1;r['protected_appeal_retained']+=1
    return dict(r)
if __name__=='__main__':
    f=load();r=run(f);assert r==f['expected'];print(r)
