import json,hashlib
from pathlib import Path
from collections import Counter
ROOT=Path(__file__).resolve().parents[1]
def load():return json.loads((ROOT/'RESEARCH/kc_peace_noncoercion_cross_batch_replay_r08_fixture.json').read_text())
def run(f):
    b=(ROOT/f['prior_path']).read_bytes();assert hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()==f['prior_blob']
    prior=next(c for c in json.loads(b)['cases'] if c['id']=='canonical')['events'][0]
    counts=Counter(dict(cases=0,identical_replay=0,conflicting_reuse=0,new_id=0,predecessor_exact=0,adjacency=0,explicit_known=0,service_continues=0,appeal_known=0,strict_new=0))
    for c in f['cases']:
        a=c['event'];new=a.get('id')!=prior['id'];identical=not new and a==prior;conflict=not new and a!=prior
        pred=a.get('predecessor')==prior['id'] and type(a.get('prior_revision')) is int and a['prior_revision']==prior['new_revision']
        adj=type(a.get('new_revision')) is int and a['new_revision']==prior['new_revision']+1
        explicit=a.get('explicit_change') is True;service=a.get('service_continues') is True;appeal=a.get('independent_appeal') is True
        counts['cases']+=1;counts['identical_replay']+=identical;counts['conflicting_reuse']+=conflict;counts['new_id']+=new;counts['predecessor_exact']+=pred;counts['adjacency']+=adj;counts['explicit_known']+=explicit;counts['service_continues']+=service;counts['appeal_known']+=appeal;counts['strict_new']+=new and pred and adj and explicit and service and appeal and a.get('new_choice')=='opt-in'
    return dict(counts)
if __name__=='__main__':
    f=load();r=run(f);assert r==f['expected'];print(r)
