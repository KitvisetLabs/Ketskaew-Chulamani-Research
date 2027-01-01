import json
from pathlib import Path
from collections import Counter
ROOT=Path(__file__).resolve().parents[1]
def load():return json.loads((ROOT/'RESEARCH/kc_peace_noncoercion_matched_choices_fixture.json').read_text())
def run(f):
    counts=Counter(dict(cases=0,eligibility_equal=0,review_equal=0,independent_route=0,nonreprisal=0,consent_explicit=0,strict=0))
    for c in f['cases']:
        r=c['rows'];assert [x['choice'] for x in r]==['opt-in','decline','silence']
        elig=all(x['eligible'] is True for x in r);review=all(type(x['review_days']) is int and x['review_days']==r[0]['review_days'] for x in r)
        independent=all(x['independent_route'] is True for x in r)
        safe=all(x[k] is False for x in r for k in ('complaint_suspends_service','sole_challenged_reviewer','intake_visible_to_challenged'))
        explicit=all(x['consent'] is (x['choice']=='opt-in') for x in r)
        counts['cases']+=1;counts['eligibility_equal']+=elig;counts['review_equal']+=review;counts['independent_route']+=independent;counts['nonreprisal']+=safe;counts['consent_explicit']+=explicit;counts['strict']+=elig and review and independent and safe and explicit
    return dict(counts)
if __name__=='__main__':
    f=load();r=run(f);assert r==f['expected'];print(r)
