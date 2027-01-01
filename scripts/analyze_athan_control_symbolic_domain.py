"""Symbolic algebra only, original test, no individuals or measured values.
LM-029 pp3–5 at https://github.com/KitvisetLabs/Love-Money-AI-GPTs/blob/1c3e206abc5d7836815985366c5b81ebe188899c/datasets/drive-import/records/methods/LM-029-sacred-ceiling-equation.jsonl
LM-028 pp1–2 preserve event-specific, non-domination scope.
"""
import json
from fractions import Fraction
from pathlib import Path
FILE=Path(__file__).resolve().parents[1]/'RESEARCH/athan_control_cross_corpus_r01.json'
def symbolic(a,b,c,d,g,n):
    if any(type(v) is not int for v in (a,b,c,d,g,n)) or 0 in (a,b,c,d) or g<1: return None
    e=b+c+d
    if e==0: return None
    f=-g*e
    P=abs(a*e)
    X=abs(Fraction(a*f,e))
    assert X==abs(a*g)
    return [str(v) for v in (e,f,P,X,Fraction(n,P*X))]
def load(): return json.loads(FILE.read_text())
if __name__=='__main__':
    d=load()
    assert all(d[k] is None for k in ('actual_person_metrics','actual_supernatural_power','actual_KC_effect','actual_n'))
    for name,args,expected in d['cases']:
        got=symbolic(*args)
        print(name,got)
        assert got==expected
