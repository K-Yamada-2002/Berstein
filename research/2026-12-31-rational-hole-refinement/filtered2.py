"""Exact per-chart correlated peak inequality plus all prior-convergent constraints."""
from fractions import Fraction as F
from verify import side,mob
from classify import cf,denom
import json,sys
from functools import lru_cache
tlo,tmax,depth=F(sys.argv[1]),F(sys.argv[2]),int(sys.argv[3])
rows=json.load(open('barriers-'+str(int(tlo*1000))+'.json'))
boxes=[]
for q,ll,hh,a,b in rows:
 l,h=F(ll),F(hh)
 for x,y,w,sg in [(l,h,a,1),(1-h,1-l,b,-1 if q==1 else 1)]:
  D=side(q,x,y,sg,w,tlo); zlo=mob(w)[0]
  assert D==1/(3+x+zlo)
  boxes.append((q,x,y,zlo))
CUT=F(740,1000); H=F(1,4),F(5,6)
def matrix(w): # denominator factors with reverse ratio theta
    a,b,c,d=1,0,0,1
    for k in w:a,b,c,d=c,d,a+int(k)*c,b+int(k)*d
    return a,b,c,d
@lru_cache(None)
def prefixmat(e):
    return [matrix(e[:j])for j in range(len(e)+1)]
@lru_cache(None)
def suffixbounds(e,terminal):
    return [tuple(sorted(cf(e[j+1:],z)for z in ((F(0),) if terminal else H)))for j in range(len(e))]
def feasible(w,terminal):
    e='3'+w; ds=denom(w) if terminal else denom(w+'2')
    zmax=max(cf(w,z) for z in ((F(0),) if terminal else H))
    mats=prefixmat(e); tails=suffixbounds(e,terminal)
    reject=[0,0,0] # peak, own-fold, disjoint prior interval
    ok=[]
    for q,l,h,beta in boxes:
        if ds*ds*(3+l+zmax)*(beta-zmax)/(3+l+beta)>CUT:reject[0]+=1;continue
        bad=False
        for j,dig in enumerate(e):
            a,b,c,d=mats[j]
            plo,phi=sorted(F(a*z+b,c*z+d)for z in (l,h))
            nlo=q*min(c*l+d,c*h+d)
            A=int(dig)+plo+tails[j][0]
            if A>tmax/2 and A*A-tmax*A-F(1,nlo*nlo)>0:
                reject[1]+=1;bad=True;break
            if terminal:
                _,_,cf_,df_=mats[-1]
                rlo=min(F(c*z+d,cf_*z+df_)for z in (l,h))
                # Any overlap with a smaller denominator is impossible.
                # n>=2,b>=3 improves both beta lower bounds. q==1 case
                # j==0 remains valid using the coarse universal beta.
                c1=F(228,1000) if nlo>=2 else F(22,100)
                c2=F(228,1000)
                if A*(c1+c2*rlo*rlo)>1:
                    reject[2]+=1;bad=True;break
        if not bad:ok.append((q,str(l),str(h)))
    return ok,reject

def run():
 terminal=[]; leaves=[]; rejected=[]; t_rejected=[];n=0
 stack=["2"]
 while stack:
  w=stack.pop();n+=1
  if w[-1]!='1':
   ok,rej=feasible(w,True)
   if ok:terminal.append([w,len(ok),ok])
   else:t_rejected.append([w,rej])
  ok,rej=feasible(w,False)
  if not ok:rejected.append([w,rej]);continue
  if len(w)==depth:leaves.append([w,len(ok),ok]);continue
  stack.extend(w+c for c in '123')
 return dict(t=[str(tlo),str(tmax)],depth=depth,nodes=n,terminals=terminal,open=leaves,rejected=rejected,terminal_rejected=t_rejected)
if __name__=='__main__':
 print(json.dumps(run()))
