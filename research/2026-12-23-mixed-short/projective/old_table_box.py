"""Exact projective open-box positive control from the old petal table.

This does not prove new closure. It proves that a concrete 3D projective
box of configurations is covered by the already verified petal row,
using the redundant fourth parameter as an exact inverse witness.
"""
from dataclasses import dataclass
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import json,lzma,sys
from certify import Graph,trans
ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/'2026-12-20-width'))
from chart import Chart,ratio_cuts,UNIT

@dataclass(frozen=True)
class I:
    lo:F
    hi:F
    @staticmethod
    def make(x):return x if isinstance(x,I) else I(F(x),F(x))
    def __add__(self,x):
        x=I.make(x);return I(self.lo+x.lo,self.hi+x.hi)
    __radd__=__add__
    def __neg__(self):return I(-self.hi,-self.lo)
    def __sub__(self,x):return self+-I.make(x)
    def __rsub__(self,x):return I.make(x)+-self
    def __mul__(self,x):
        x=I.make(x);s=[a*b for a,b in product((self.lo,self.hi),(x.lo,x.hi))]
        return I(min(s),max(s))
    __rmul__=__mul__
    def __truediv__(self,x):
        x=I.make(x);assert x.lo*x.hi>0
        return self*I(1/x.hi,1/x.lo)
    def inside(self,a,b):return a<self.lo<=self.hi<b
    def report(self):return [str(self.lo),str(self.hi)]

p=ROOT/'2026-12-20-width';cfg=json.loads((p/'petal.json').read_text())
chart=Chart(tuple(cfg['bans']),cfg['width'],cfg['grid'],cfg['scale'],memory=1,group=cfg['group'])
i=chart.index[chart.key((2,)*20)];N=chart.n
k=-4;row=(2*(i*N+i))*cfg['width']+cfg['width']+k
data=lzma.decompress((p/'petal.txt.xz').read_bytes()).splitlines()
assert row==1012 and list(map(int,data[row].split()))==[1,2,4,34]
G=Graph(sys.argv[1]);j=G.hi
from graph_partial import one,Q as GUNIT
expected, hub = one(cfg['bans'])
assert G.hi==G.hj==hub
for n,(tr,a,b,w,p,s0) in enumerate(expected):
    assert G.rows[n]==tr and G.hl[n]==(F(a,GUNIT),F(b,GUNIT))
    assert G.parts[n]==(p,s0)
assert len(expected)==G.N
# Rational invariant hull coordinates (distinct from the old true-extrema coords).
l,h=G.hl[j];mid,rad=(h+l)/2,(h-l)/2
L=(rad,mid,0,1);Liv=(1,-mid,0,rad)
r=F('.41421356237');t=F('.72');z=F('.75')
def raw(r,s,t,z):return s+t*r-z*r*s,1-z*r,t-z*s,-z
def project(H):
    A,B,C,D=trans(L,H,L)
    assert B>0 and C>0
    W=B+C
    return A/W,C/W,(D+A)/W
center=project(raw(r,r,t,z));w=F(1,10**6)
a,q,zp=[I(x-w,x+w) for x in center]
# Convert arbitrary box H back to raw x,y coefficients.
H=trans(Liv,(a,1-q,q,zp-a),Liv)
A,B,C,D=H
lam=B-r*D
assert lam.lo>0
s=(A-r*C)/lam
t2=(C-s*D)/lam
z2=-D/lam
assert t2.lo>0
sh=chart.shapes[i]
assert F(sh[0],UNIT)<r<F(sh[1],UNIT)
assert s.inside(F(sh[0],UNIT),F(sh[1],UNIT))
E=chart.ends[i]
m=I(F(E[0],UNIT),F(E[1],UNIT));M=I(F(E[2],UNIT),F(E[3],UNIT))
def P(x,r):return x/(1+r*x)
lm,lM=P(m,r),P(M,r);rm,rM=P(m,s),P(M,s)
lw=lM-lm;rw=(rM-rm)*t2
ratio=rw/lw
T=cfg['ratio_parts'];cuts=ratio_cuts(cfg['width'],T,cfg['scale'])
assert ratio.inside(F(cuts[(cfg['width']+k)*T],UNIT),F(cuts[(cfg['width']+k+1)*T],UNIT))
height=(z2-lm-t2*rm)/(lw+rw)
assert height.inside(F(4,36),F(34,36))
# Verify actual all-2 past open parameter neighborhood in this projective box.
R=(F('.41421356236'),F('.41421356239'))
assert (1+R[0])**2<2<(1+R[1])**2
v=F(1,10**8)
vals=[project(raw(r0,s0,t0,z0)) for r0,s0,t0,z0 in product(R,R,(t-v,t+v),(z-v,z+v))]
for x,box in zip(zip(*vals),(a,q,zp)):
    assert box.lo<min(x)<=max(x)<box.hi
print(json.dumps({'row':row,'state':i,'projective_state':j,'center':[str(x) for x in center],
    'projective_box':[x.report() for x in (a,q,zp)],
    'inverse_s':s.report(),'inverse_t':t2.report(),'inverse_height':z2.report(),
    'old_ratio':ratio.report(),'old_height':height.report(),
    'physical_r_s':list(map(str,R)),'physical_t':list(map(str,(t-v,t+v))),
    'physical_height':list(map(str,(z-v,z+v))),
    'decimal':{'center':[float(x) for x in center],'ratio':[float(ratio.lo),float(ratio.hi)],'height':[float(height.lo),float(height.hi)]}},indent=2))
