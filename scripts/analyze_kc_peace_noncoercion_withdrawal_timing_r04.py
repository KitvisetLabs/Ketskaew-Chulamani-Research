import json,hashlib
from pathlib import Path
from collections import Counter
ROOT=Path(__file__).resolve().parents[1]
def load():return json.loads((ROOT/'RESEARCH/kc_peace_noncoercion_withdrawal_timing_r04_fixture.json').read_text())
def run(f):
    b=(ROOT/f['prior_path']).read_bytes();assert hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()==f['prior_blob']
    assert json.loads(b)['expected']['strict']==2
    counts=Counter(dict(cases=0,trace_valid=0,voluntary_known=0,continuation_known=0,appeal_known=0,strict=0,before_accepted=0,after_accepted=0))
    for c in f['cases']:
        trace=c['trace'];before=trace==['received','withdrawn'];after=trace==['received','independent-review','withdrawn'];valid=before or after
        vol=c.get('consent_to_withdraw') is True;cont=c.get('service_continues') is True;appeal=c.get('independent_appeal_available') is True
        accept=valid and vol and cont and appeal
        counts['cases']+=1;counts['trace_valid']+=valid;counts['voluntary_known']+=vol;counts['continuation_known']+=cont;counts['appeal_known']+=appeal;counts['strict']+=accept;counts['before_accepted']+=accept and before;counts['after_accepted']+=accept and after
    return dict(counts)
if __name__=='__main__':
    f=load();r=run(f);assert r==f['expected'];print(r)
