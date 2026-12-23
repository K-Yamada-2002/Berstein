from pathlib import Path
from fractions import Fraction as Q
import contextlib,io,runpy,json,sys
H=Path(__file__).resolve().parent
with contextlib.redirect_stdout(io.StringIO()):
    A=runpy.run_path(str(H/'emit-atlas.py'))
bounds,mat=A['bounds'],A['matrix']
P,desc,records,inputs=A['P'],A['descs'],A['records'],A['inputSides']
D=Path(sys.argv[1]); bitmap=(D/'adopted.bin').read_bytes()
assert len(bitmap)==26*26*281*32 and bitmap.count(1)==4260954
def arm(w,i):
    par,shape,raw,rows=inputs[i]
    assert len(w)%2==par and w.endswith(desc[i][0])
    _,_,c,d=mat(w)
    assert shape[0]<=Q(c,d)<=shape[1]
    lo,hi=[raw[e] for e in rows[0][-2:]]
    den=lambda x:(c*x+d)**2
    return shape,lo,hi,bounds(w,*lo),bounds(w,*hi),tuple(map(den,lo))
def mix(q,l,h):return (1-q)*l+q*h
span=Q('4.52'),Q('4.52074150')
q=lambda n:str(n.numerator) if n.denominator==1 else f'({n.numerator}/{n.denominator})'
box=lambda x:'⟨'+','.join(map(q,x))+'⟩'
word=lambda w:'['+','.join(['one','two','three'][int(d)-1] for d in w)+']'
chart=[]
for row in json.loads((D/'roots.json').read_text())['table']['rows']+[dict(
    a='121212131',b='131212122',center=3,geometry=550,bin=-36,
    types=list(range(2,29)),band=['1/32','29/32'])]:
    if row['center']!=3: continue
    L,R,g,b,T=(row[k] for k in ('a','b','geometry','bin','types'))
    a,z=divmod(g,26); l=arm(L,a);r=arm(R,z)
    assert all(bitmap[(g*281+b+140)*32+j]==1 for j in T)
    lo,hi=[Q(i) for i in row['band']]
    cut=(Q(51,50)**b,Q(51,50)**(b+1))
    assert cut[0]<=l[5][0]/r[5][1]<=l[5][1]/r[5][0]<=cut[1]
    nums=(3+mix(lo,l[3][1]+r[3][1],l[4][1]+r[4][1]),3+mix(hi,l[3][0]+r[3][0],l[4][0]+r[4][0]))
    if nums[0]>=span[1] or nums[1]<=span[0]: continue
    assert lo*32==int(lo*32) and hi*32==int(hi*32)
    chart.append((nums[0],nums[1],L,R,g,b,T,int(lo*32),int(hi*32),l,r,cut))
c=span[0]; selected=[]
while c<span[1]:
    poss=[y for y in chart if y[0]<=c<y[1]]
    if not poss: raise RuntimeError((float(c),[(float(a),float(b),l,r)for a,b,l,r,*_ in chart]))
    best=max(poss,key=lambda x:x[1]); c=min(span[1],best[1]); selected.append(best)
for a,b,l,r,*_ in selected: print(l,r,float(max(a,span[0])),float(min(b,span[1])))
(D/'selected-positive.json').write_text(json.dumps([list(map(str,x[:4]))for x in selected]))
s=['import RightAttachGuard','import TernaryAnnulusWide','namespace Berstein.RightAttach',
  'open Berstein.GuardTree Berstein.DirectChart Berstein.TernaryAnnulus.WideRoot Berstein.RightAttachGuard']
for i,(a,b,L,R,g,bn,T,lo,hi,l,r,cut) in enumerate(selected):
    s.append(f'''def chart{i} : Chart :=
  {{ arms := ⟨{word(L)},{word(R)}⟩
    leftData := ({box(l[1])},{box(l[2])})
    rightData := ({box(r[1])},{box(r[2])})
    leftShape := {box(l[0])}
    rightShape := {box(r[0])}
    ratioBin := {box(cut)}
    geometry := {g}
    bin := {bn}
    loType := {lo}
    hiType := {hi-1}
    bits := List.replicate 32 true }}
def root{i} : Item := ⟨⟨⟨chart{i},{box((max(a,span[0]),min(b,span[1]))) }⟩,{T}⟩,{i}⟩''')
s += [f'def span : QBounds := {box(span)}',
      'def rows : List Item := ['+','.join(f'root{i}' for i in range(len(selected)))+']',
      'end Berstein.RightAttach','']
(D.parent/'RightAttachRoots.lean').write_text('\n'.join(s))
