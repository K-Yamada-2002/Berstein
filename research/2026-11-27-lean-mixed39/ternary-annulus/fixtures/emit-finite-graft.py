from pathlib import Path
from itertools import groupby
from fractions import Fraction as Q
import contextlib,io,runpy,json,sys
H=Path(__file__).resolve().parent
with contextlib.redirect_stdout(io.StringIO()):
    A=runpy.run_path(str(H/'emit-atlas.py'))
rows=json.loads((H/'graft-chain.json').read_text())
bounds,mat=A['bounds'],A['matrix']
P,desc,records,inputs=A['P'],A['descs'],A['records'],A['inputSides']
bitmap=(Path(sys.argv[1])/'adopted.bin').read_bytes()
assert len(bitmap)==8092800 and bitmap.count(1)==5851660
span=(Q('4.51050494'),Q('4.51125527'))
q=lambda n:str(n.numerator) if n.denominator==1 else f'({n.numerator}/{n.denominator})'
box=lambda x:'⟨'+','.join(map(q,x))+'⟩'
word=lambda w:'['+','.join(['one','two','three'][int(d)-1] for d in w)+']'
def arm(w,i):
    par,shape,raw,rows=inputs[i]
    assert len(w)%2==par and w.endswith(desc[i][0])
    _,_,c,d=mat(w)
    assert shape[0]<=Q(c,d)<=shape[1]
    lo,hi=[raw[e] for e in rows[0][-2:]]
    den=lambda x:(c*x+d)**2
    return shape,lo,hi,bounds(w,*lo),bounds(w,*hi),tuple(map(den,lo))
def mix(q,l,h):return (1-q)*l+q*h
def exactgrid(b):return Q(51,50)**b
last=None
corpus=[]
for (u,v,g,b),it in groupby(rows,lambda z:(z['u'],z['v'],z['geometry'],z['bin'])):
    L,R='1212'+u,'1311'+v
    a,z=g//30,g%30; l=arm(L,a);r=arm(R,z)
    T=[x['type'] for x in it]
    assert all(bitmap[(g*281+b+140)*32+j]==1 for j in T)
    fracs=[(0,32) if j==0 else (j-1,j+1) for j in T]
    assert all(a1<=b0 for (a0,b0),(a1,b1) in zip(fracs,fracs[1:]))
    lo,hi=fracs[0][0],fracs[-1][1]
    cut=(exactgrid(b),exactgrid(b+1))
    assert cut[0]<=l[5][0]/r[5][1]<=l[5][1]/r[5][0]<=cut[1]
    target=(3+mix(Q(lo,32),l[3][1]+r[3][1],l[4][1]+r[4][1]),
            3+mix(Q(hi,32),l[3][0]+r[3][0],l[4][0]+r[4][0]))
    if last is None:assert target[0]<=span[0]
    else:assert target[0]<=last,(L,R,float(target[0]-last))
    last=target[1]
    i=len(corpus)
    chart=f'''def chart{i} : Chart :=
  {{ arms := ⟨{word(L)},{word(R)}⟩
    leftData := ({box(l[1])},{box(l[2])})
    rightData := ({box(r[1])},{box(r[2])})
    leftShape := {box(l[0])}
    rightShape := {box(r[0])}
    ratioBin := {box(cut)}
    geometry := {g}
    bin := {b}
    loType := {lo}
    hiType := {hi-1}
    bits := List.replicate 32 true }}
def root{i} : WideGraft := ⟨⟨chart{i},{box(target)}⟩,{T}⟩'''
    corpus.append(chart)
assert last>=span[1]
s=['import TernaryAnnulusWide','namespace Berstein.TernaryAnnulus.FiniteGraft',
'open Berstein.DirectChart Berstein.GuardTree Berstein.TernaryAnnulus.WideRoot',
'/-- Synthetic chart flags mark the comparison parameters only. Actual adoption is checked in the immutable bitmap. -/']
s.extend(corpus)
s+=[f'def span : QBounds := {box(span)}','def roots : List WideGraft := ['+', '.join('root'+str(i) for i in range(len(corpus)))+']','end Berstein.TernaryAnnulus.FiniteGraft','']
(H.parent/'TernaryAnnulusFiniteData.lean').write_text('\n'.join(s))
print(len(corpus),'groups from',len(rows),'original length-four grafts')
