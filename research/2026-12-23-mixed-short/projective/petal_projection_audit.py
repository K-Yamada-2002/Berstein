"""Inspect the full image of the known petal recurrent set in 3D coordinates.

Uses actual tail-hull normalized coordinates x,y∈[-1,1] with rational
enclosures of the two normalized shape parameters. All bilinear coefficients
are multi-affine functions of (rho,sigma,lambda,2Z-1).
"""
from pathlib import Path
from fractions import Fraction as F
from itertools import product
import json,lzma,sys
ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/'2026-12-20-width'))
from chart import Chart,ratio_cuts,UNIT

p=ROOT/'2026-12-20-width';cfg=json.loads((p/'petal.json').read_text())
ch=Chart(tuple(cfg['bans']),cfg['width'],cfg['grid'],cfg['scale'],memory=1,group=cfg['group'])
rows=[list(map(int,x.split())) for x in lzma.decompress((p/'petal.txt.xz').read_bytes()).splitlines()]
def R(r,m,M):return r*(M-m)/(2+r*(M+m))
sh=[]
for (rl,rh),(ml,mh,Ml,Mh) in zip(ch.shapes,ch.ends):
    sh.append((R(F(rl,UNIT),F(mh,UNIT),F(Ml,UNIT)),R(F(rh,UNIT),F(ml,UNIT),F(Mh,UNIT))))
W,T,D=cfg['width'],cfg['ratio_parts'],cfg['grid'];cuts=ratio_cuts(W,T,cfg['scale'])
margin=F(10);bad=set();qlo=F(1);qhi=F(0);amax=F(0);zmax=F(0);scanned=0
for row,values in enumerate(rows):
    for low,high in zip(values[::2],values[1::2]):
        g,k=divmod(row,W);i,j=divmod(g//2,ch.n);sg=-1 if g%2 else 1
        lam=(F(cuts[k*T],UNIT),F(cuts[(k+1)*T],UNIT))
        assert 0<low<high<D
        for r,s,l,Z in product(sh[i],sh[j],lam,(F(2*low,D)-1,F(2*high,D)-1)):
            h=(1+l)*Z
            A=s+sg*l*r-h*r*s;B=1+sg*l*r*s-h*r
            C=sg*l+r*s-h*s;d=r+sg*l*s-h
            m=min(B-abs(A),sg*C-abs(A));margin=min(margin,m)
            if m<=0:bad.add(row)
            W0=B+sg*C
            assert W0>0
            q=sg*C/W0;a=A/W0;z=(d+sg*A)/W0
            qlo=min(qlo,q);qhi=max(qhi,q);amax=max(amax,abs(a));zmax=max(zmax,abs(z));scanned+=1
assert not bad and margin>F('0.1269') and qlo>F('.18') and qhi<F('.64') and amax<F('.156') and zmax<F('.968')
print(json.dumps({'rows':len(rows),'corner_checks':scanned,'nonmonotone_enclosure_rows':len(bad),
    'min_margin':str(margin),'decimal_margin':float(margin),
    'q_bounds':[str(qlo),str(qhi)],'a_abs_upper':str(amax),'z_abs_upper':str(zmax),
    'decimal_bounds':{'q':[float(qlo),float(qhi)],'a':float(amax),'z':float(zmax)}},indent=2))
