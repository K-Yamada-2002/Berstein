"""Raw-forbidden-word independent exact check of physical prefix pair."""
from pathlib import Path
from fractions import Fraction as F
import json
cfg=json.loads(Path('research/2026-12-23-wave-conditioned/hazel-config.json').read_text())
B=cfg['bans'];Q=1<<40
L='333332111311';R='331323231213'
assert all(x not in L and x not in R for x in B) and len(L)%2==len(R)%2==0
def endpoint(prefix,low,first_digits='123'):
 m=max(map(len,B))-1;ctx=prefix[-m:];parity=0;first=True;seen={};word=''
 while (ctx,parity,first)not in seen:
   seen[ctx,parity,first]=len(word)
   order=('321'if low^bool(parity)else'123')
   chosen=next(d for d in order if (not first or d in first_digits)and all(b not in ctx+d for b in B))
   word+=chosen;ctx=(ctx+chosen)[-m:];parity^=1;first=False
 p=seen[ctx,parity,first]
 return (word[:p]+word[p:]*100)[:100],word[:p],word[p:]
def apply(w,a,b):
 for d in reversed(w):a,b=1/(int(d)+b),1/(int(d)+a)
 return a,b
def shape(w):
 r=F(0)
 for d in w:r=1/(int(d)+r)
 return r
def ends(prefix,first='123'):
 a,st0,p0=endpoint(prefix,True,first);b,st1,p1=endpoint(prefix,False,first)
 m0,m1=apply(a,F(0),F(1));M0,M1=apply(b,F(0),F(1))
 return (m0,m1,M0,M1),[st0,p0,st1,p1]
rx,ry=shape(L),shape(R)
assert (rx,ry)==(F(14846,26485),F(14653,54730))
assert F(616137460196,Q)<=rx<=F(616835694063,Q)
assert F(294339616653,Q)<=ry<=F(297671108893,Q)
le,lp=ends(L);re,rp=ends(R,'23')
def physical_width(prefix,e):
 m0,m1,M0,M1=e
 a,b=apply(prefix,m1,M0);c,d=apply(prefix,m0,M1)
 assert a<b and c<d
 return b-a,d-c
wl=physical_width(L,le);wr=physical_width(R,re)
rho0,rho1=wr[0]/wl[1],wr[1]/wl[0]
assert F(121656564579,Q)<=rho0<=rho1<=F(121686246515,Q)
m0,m1,M0,M1=le
def norm(z,m,M):return (z-m)/(M-m)*(1+rx*M)/(1+rx*z)
bands=[]
for d in'123':
 if any(b in L+d for b in B):continue
 child,_=ends(L+d);a,b=apply(d,child[0],child[3])
 lo=max(F(0),norm(a,m1,M1));hi=min(F(1),norm(b,m0,M0))
 bands.append((lo/(1+rho1),(hi+rho1)/(1+rho1),d))
bands.sort()
glo=max(b for a,b,d in bands if d!='1');ghi=min(a for a,b,d in bands if d=='1')
assert glo<F(70,128)<F(71,128)<ghi
print(json.dumps(dict(left=L,right=R,shapes=[str(rx),str(ry)],left_tail=lp,right_tail=rp,
 width_left=list(map(str,wl)),width_right=list(map(str,wr)),ratio=[str(rho0),str(rho1)],
 gap=[str(glo),str(ghi)],bands=[dict(digit=d,lo=str(a),hi=str(b))for a,b,d in bands]),indent=2))
