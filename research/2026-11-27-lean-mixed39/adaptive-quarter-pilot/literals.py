from fractions import Fraction as Q
from math import floor,ceil
from pathlib import Path
import json, random
meta=json.loads(Path('g.json').read_text())
states=meta['geometry']; bans=meta['forbidden']; p=Q(509,500)
cs={w[:i] for w in bans for i in range(len(w))}
def step(s,d):
    c,o,t=states[s]; c+=d
    if any(c.endswith(b) for b in bans): return None
    return states.index([max((s for s in cs if c.endswith(s)),key=len),1-o,(t+d)[-2:]])
edges=[[step(s,d) for d in '123'] for s in range(56)]
def per(s, h):
    w='';seen={}
    while (s,h) not in seen:
        seen[s,h]=len(w)
        digits=[i for i,e in enumerate(edges[s]) if e is not None]
        d=(min if h else max)(digits);s=edges[s][d];w+=str(d+1);h=not h
    k=seen[s,h];pre=w[:k];cyc=w[k:]
    return pre,cyc
def matrix(w):
    a,b,c,d=1,0,0,1
    for j in map(int,w): a,b,c,d=b,a+j*b,d,c+j*d
    return a,b,c,d
def box(w,per):
    pre,cyc=per
    a,b,c,d=matrix(w+pre+(cyc*80)[:80])
    return sorted((a*x+b)/(c*x+d) for x in (Q(1,4),Q(4,5)))
def ends(w,s):
    return [per(s,bool(states[s][1])!=bool(i)) for i in (0,1)] # even low is numeric low, i0 needs max digit; odd reversed
def D(w,t):
    a,b,c,d=matrix(w)
    return [c*x+d for x in box('',t)]
def ext(w,s):
    for d in w: s=step(s,d)
    return s
def ratios(l,r,st,tt):
    a,b=D(l,ends(l,st)[0]); c,d=D(r,ends(r,tt)[0])
    return (a/d)**2,(b/c)**2
def band(l,r,s,t,i):
    result=[]
    for w,u in ((l,s),(r,t)):
      l_,h_=map(lambda a:box(w,a),ends(w,u))
      result.append([(1-Q(i,64))*x+Q(i,64)*y for x,y in zip(l_,h_)])
    return [3+a+b for a,b in zip(*result)]
# Parent and child ratios and interval order use independent exact arithmetic.
ROWS=[(9,-155,21,[(2,0,3,9,-35,-34,37,47)]),
      (175,-43,2,[(20,14,19,2,24,25,6,61),(6,1,7,8,75,76,33,63)])]
def examine(g,k,i,hs,l,r):
    s,t=divmod(g,56)
    a,b=ratios(l,r,s,t)
    if not p**k<a<=b<p**(k+1): return
    low=band(l,r,s,t,i); high=band(l,r,s,t,i+1); prev=low
    if low[1]>=high[0]: return
    for u,v,x,y,b0,b1,j0,j1 in hs:
        ll,rr=l+meta['ext'][u],r+meta['ext'][v]
        assert (ext(meta['ext'][u],s),ext(meta['ext'][v],t))==(x,y)
        a,b=ratios(ll,rr,x,y)
        if not p**b0<a<=b<p**(b1+1): return
        Bl, Bh=band(ll,rr,x,y,j0),band(ll,rr,x,y,j1)
        if Bl[1]>prev[0]: return
        if g==175:
            if u == 20 and Bh[1]>=high[0]: return
            if u == 6 and Bl[0]<=low[1]: return
        prev=Bh
    if high[1]>prev[0]: return
    return l,r
if __name__=='__main__':
    rng=random.Random(20261218)
    pools=[set() for _ in states]
    for _ in range(16000):
        w='11111'; s=1
        for j in range(13):
            d,t=rng.choice([(str(i+1),t) for i,t in enumerate(edges[s]) if t!=None])
            w+=d;s=t
            if j>=3:pools[s].add(w)
    for g,k,i,hs in ROWS:
        s,t=divmod(g,56)
        candl,candr=sorted(pools[s],key=lambda x:(len(x),x)),sorted(pools[t],key=lambda x:(len(x),x))
        done=False
        for l in candl[:500]:
          for r in candr[:500]:
            if examine(g,k,i,hs,l,r):
                print(g,l,r, [float(x) for x in ratios(l,r,s,t)],flush=True)
                done=True;break
          if done:break
        assert done, g
