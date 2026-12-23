"""Propose the first five length-four annulus guard packs using exact rationals."""
import explore_guard as G
from pathlib import Path
import json,sys
P="311131312131"
C=G.Q("4.52078001")
rootpairs=G.base[36:81]
book=['import AnnulusTemplate','namespace Berstein.RightAnnulusReference',
      'open Berstein.RightAnnulusWindow Berstein.GuardTree Berstein.GuardCases HallRay.ContinuedFraction',
      'def period : Word := [three,one,one,one,three,one,three,one,two,one,three,one]']
def lit(w):return '['+', '.join({'1':'one','2':'two','3':'three'}[d] for d in w)+']'
heads=('121213321312131','131212331312131')
for i,(l,r,*_) in enumerate(rootpairs):
    assert l.startswith(heads[0]) and r.startswith(heads[1])
    book.append(f'def T{i} : Template := ⟨{lit(heads[0])},{lit(heads[1])},period,{lit(l[15:])},{lit(r[15:])}⟩')
book += ['def templates : List Template := ['+', '.join(f'T{i}' for i in range(45))+']',
         'end Berstein.RightAnnulusReference']
Path('RightAnnulusTemplates.lean').write_text('\n'.join(book)+'\n')

def w(s):return '['+','.join(s)+']'
def case(a,b):return f'({a},"{b}")'
for n in range(1,6):
    entries=[]
    body=['import RightGuardAll','namespace Berstein.RightAnnulusReference',
          'open Berstein.GuardCases Berstein.ProtectedRightGuard',
          'set_option maxHeartbeats 0', 'set_option maxRecDepth 10000']
    for i,(l,r,*_) in enumerate(rootpairs):
        u,v=l[:15]+P*n+l[15:],r[:15]+P*n+r[15:]
        xs,st=G.generate(u,v,C,24)
        body += [f'def root{n}_{i} : Profile × List (Int × String) :=',
                 f'  (mkProfile {w(u)} {w(v)} ({C.numerator}/{C.denominator}),',
                 '   ['+',\n    '.join(case(k,t) for k,t in xs)+'])']
        entries.append(dict(i=i,n=n,l=u,r=v,trees=len(xs),nodes=sum(map(lambda x:len(x[1]),xs))))
    body += [f'def pack{n} : List (Profile × List (Int × String)) := ['+
             ', '.join(f'root{n}_{i}' for i in range(len(rootpairs)))+']',
             'end Berstein.RightAnnulusReference']
    Path(f'RightAnnulusReference{n}.lean').write_text('\n'.join(body)+'\n')
    print(json.dumps(entries,separators=(',',':')))
