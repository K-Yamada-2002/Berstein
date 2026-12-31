"""Prove the exact H2 value for every maximizing path reported by the
guard-only context comparison. Other mask caps are strictly larger by
the rational enclosures; no closed cover is claimed."""
from fractions import Fraction as F
from math import isqrt
from pathlib import Path
import json

def mat(w):
    a,b,c,d=1,0,0,1
    for n in w:a,b,c,d=b,a+n*b,d,c+n*d
    return a,b,c,d

def transform(w,x):
    a,b,c,d=mat(w);p,q=x
    r,s=a*p+b,a*q;t,u=c*p+d,c*q;den=t*t-10*u*u
    return (r*t-10*s*u)/den,(s*t-r*u)/den

def cf(path):
    pre,period=path;a,b,c,d=mat(period)
    assert c>0 and b>0
    disc=(d-a)**2+4*b*c
    k=isqrt(disc//10);assert 10*k*k==disc
    return transform(pre,(F(a-d,2*c),F(k,2*c)))

D=json.loads(Path('source-context-guard.json').read_text())
masks=[]
for r in D['results']:
    if r['H2']!=0:
        assert r['H2']==r['E11']==1
        continue
    assert r['E11']==-1
    for edge in r['best']:
        a,b=cf(edge['left']);c,d=cf(edge['right'])
        assert (3+a+c,b+d)==(F(16867,3834),F(-107,3834))
    masks.append(r['mask'])
assert masks==[159,191,223,255]
print(json.dumps({'H2_exact_masks':masks,'mandatory_sources':[8,11,13,22,27,33],'optional_sources':[30,31],
    'other_masks_strictly_above_E11':252,
    'exact_value':['16867/3834','-107/3834','sqrt(10)'],
    'scope':'guard only; no central cover or interval inferred'},indent=2))
