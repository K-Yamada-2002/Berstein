"""Exact second check of all 434 rows, infinite maxima, 1396 signed exits.
Does not import candidate or exit verifier. Rational cylinder endpoints,
quadratic comparisons and explicit periodic phase coverage."""
from fractions import Fraction as F
from math import lcm
from functools import cache
from collections import Counter
import sys,json
from pathlib import Path
class Q:
    def __init__(self,a,b,D):self.a,self.b,self.D=F(a),F(b),D
    def __add__(self,t):
        if not isinstance(t,Q):t=Q(t,0,self.D)
        assert t.D==self.D
        return Q(self.a+t.a,self.b+t.b,self.D)
    def __neg__(self):return Q(-self.a,-self.b,self.D)
    def __sub__(self,t):return self+-t
    def times(self,n):return Q(self.a*n,self.b*n,self.D)
    def inv(self):
        n=self.a*self.a-self.D*self.b*self.b
        return Q(self.a/n,-self.b/n,self.D)
    def sgn(self):
        a,b,D=self.a,self.b,self.D
        if not b:return (a>0)-(a<0)
        if b<0:return -(-self).sgn()
        if a>=0:return 1
        return (b*b*D>a*a)-(b*b*D<a*a)
    def key(self):
        A=lcm((self.a*2).denominator,(self.a*self.a-self.D*self.b*self.b).denominator)
        return (A,int(-2*A*self.a),int(A*(self.a*self.a-self.D*self.b*self.b)),1 if self.b>0 else -1)
def expand(x):
    seen={};words=[]
    while (x.a,x.b) not in seen:
        assert len(words)<1000 and x.sgn()>0 and (x-1).sgn()<0
        seen[x.a,x.b]=len(words)
        x=x.inv()
        d=next((j for j in range(1,4) if (x-j).sgn()>0 and (x-(j+1)).sgn()<0),None)
        assert d is not None
        words.append(str(d));x=x-d
    j=seen[x.a,x.b];w=''.join(words);return w[:j],w[j:]
def digits(arm,n):return (arm[0]+arm[1]*(n//len(arm[1])+2))[:n]
@cache
def mat(w):
    a,b,c,d=1,0,0,1
    for i in map(int,w):a,b,c,d=b,a+i*b,d,c+i*d
    return a,b,c,d
@cache
def hull(w):
    # Direct evaluation at 0 and 1, rather than scaled integer floors.
    x,y=F(0),F(1)
    for a in reversed(w):x,y=1/(int(a)+x),1/(int(a)+y)
    return min(x,y),max(x,y)
def h_bounds(w,i,R):
    a,b=hull(w[i-R:i][::-1]);c,d=hull(w[i+1:i+R+1])
    return int(w[i])+a+c,int(w[i])+b+d
R=48
def max_decision(x,w,y,b):
    n=2*R+max(len(u)+len(v) for u,v in (x,y))+4
    W=digits(x,n)[::-1]+'3'+w+'3'+digits(y,n)
    two=(n,n+len(w)+1)
    higher=[];uncertain=[];checks=0
    for i in range(R,len(W)-R):
        if W[i]!='3' or i in two:continue
        l,h=h_bounds(W,i,R);checks+=1
        if (b-l).sgn()<0:higher.append(i-n)
        elif (b-h).sgn()<=0:uncertain.append(i-n)
    if higher:return False,checks
    assert not uncertain, (x,w,y,uncertain)
    return True,checks
def seam(period,word,b):
    n=2*R+len(period)+2
    # Whole window includes phase preceding seam, all mixed sites, and every
    # unmodified periodic phase; any farther center's window repeats.
    W=(period*n)[-n:]+word+'2'*n
    checks=0
    for i in range(R,n+len(word)):
        if W[i]!='3':continue
        l,h=h_bounds(W,i,R);checks+=1
        assert (b-h).sgn()>0, (period,word,i-n)
    return checks
def exit_check(arm,k,v,b,inc):
    head,p=arm;phase=p[k%len(p):]+p[:k%len(p)]
    l,h=hull(digits(('',phase),65));L,H=hull(v+'2'*65)
    # prefix parity reverses the order exactly when odd.
    want_inc=bool(inc)^bool((len(head)+k)%2)
    assert (L>h if want_inc else H<l)
    return seam(phase,v,b)
def load_lines(path):
    out={}
    for row in Path(path).read_text().splitlines()[1:]:
        f=row.split();_,A,B,C,e=map(int,f[:5])
        x=('' if f[5]=='.' else f[5],f[6]);w='' if f[7]=='.' else f[7];y=('' if f[8]=='.' else f[8],f[9])
        out[(A,B,C,e,x,w,y)]=[tuple((int(a),v)) for a,v in (z.split('/') for z in f[10:])]
    return out
seen=set();count=Counter();saved=load_lines(sys.argv[2]);keys=Counter()
for row in Path(sys.argv[1]).read_text().splitlines():
    A,l,n,s,t,e=map(int,row.split()[:6]);w=row.split()[6];w='' if w=='.' else w
    a,q,r,d=mat(w);sig=a*d-q*r
    assert d==s and q<=r and abs(sig)==1
    D=t*t-4*l*n;U=Q(F(t,2*l*s),F(e,2*l*s),D)
    x=expand(U-3-F(q,s));y=expand(U-3-F(r,s));b=U+U.inv().times(F(sig,s*s))
    key=b.key();assert key[0]==A and (b-F(41,10)).sgn()>0 and (b-F(108,25)).sgn()<0
    ok,ncheck=max_decision(x,w,y,b);count['height_windows']+=ncheck
    if not ok:count['higher']+=1;continue
    s_key=(*key,x,w,y);assert s_key in saved and s_key not in seen;seen.add(s_key);keys[key]+=1
    changes=saved[s_key]
    for j,(k,v) in enumerate(changes):count['exit_windows']+=exit_check(x if j<2 else y,k,v,b,j%2)
    if sig<0:count['even']+=1
    elif x==y:
        assert w==w[::-1] and changes[0]==changes[2];count['mirror']+=1
    else:
        assert not x[0] and not y[0]
        m1=mat(x[1]*2);m2=mat(y[1]*2)
        assert m1[0]+m1[3]==m2[0]+m2[3]
        count['exit_windows']+=seam(x[1],'3',b)+seam(y[1],'3',b)
        L=hull('3'+'2'*65);xx=hull(digits(x,65));yy=hull(digits(y,65))
        least=min(xx[0]-L[1],yy[0]-L[1]);greatest=max(xx[1]-L[0],yy[1]-L[0])
        assert least>0 and 4*greatest<9*s*s*least
        count['paired']+=1
assert seen==set(saved)
count['words']=len(seen);count['heights']=len(keys);count['exit_choices']=4*len(seen)
print(json.dumps(dict(count),sort_keys=True,indent=2))
