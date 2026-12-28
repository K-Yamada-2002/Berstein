"""Search short refinements of the newly verified 10-state projective language.
Discovery float extrema, then exact rational 100-digit enclosure for selected guards.
Does not claim closure or any spectral inclusion.
"""
import itertools,json,math,sys
from functools import lru_cache
from fractions import Fraction as F
BASE=("1313","3131","21312")
A="123"
def legal(w,b):return not any(s in w for s in b)
def chart(b):
    lab=sorted(set(A)|{w[:i] for w in b for i in range(1,len(w))},key=lambda s:(len(s),s))
    lab=[w for w in lab if legal(w,b)];ids={w:i for i,w in enumerate(lab)}
    def state(w):
        if not legal(w,b):return -1
        return ids[max((s for s in lab if w.endswith(s)),key=len)]
    edges=[[state(w+d) for d in A] for w in lab]
    # Keep all one-sided graph states for later root construction; for
    # bi-infinite guard only iteratively retain incoming+outgoing.
    live=set(range(len(lab)))
    while True:
        out={i for i in live if any(j in live for j in edges[i])}
        inc={j for i in live for j in edges[i] if j in live}
        nxt=out&inc
        if nxt==live:break
        live=nxt
    if not live:return lab,edges,set(),[],[]
    f=[[] for _ in lab];r=[[] for _ in lab]
    for i in live:
        for d,j in enumerate(edges[i],1):
            if j in live:f[i].append((d,j));r[j].append((d,i))
    return lab,edges,live,f,r
def greedy(E,q,n=55):
    S={q};res=[]
    for k in range(n):
        z=[(d,j) for i in S for d,j in E[i]]
        if not z:raise ValueError
        d=(min if k%2==0 else max)(d for d,j in z)
        res.append(d);S={j for e,j in z if e==d}
    return res
def val(w):
    x=.5
    for d in reversed(w):x=1/(d+x)
    return x
def exval(w):
    l,h=F(1,4),F(4,5)
    for d in reversed(w):l,h=1/(d+h),1/(d+l)
    return l,h
def calc(b,exact=False):
    lab,edges,live,f,r=chart(b)
    if not live:return None
    if exact:
        L={i:exval(greedy(r,i,100)) for i in live}
        R={i:exval(greedy(f,i,100)) for i in live}
        scores=[(3+L[i][0]+R[j][0],3+L[i][1]+R[j][1],i,j)
                for i in live for d,j in f[i] if d==3]
        if not scores:return None
        q=max(scores,key=lambda x:x[1])
        return dict(bans=list(b),n=len(lab),live=len(live),guard_lower=str(max(z[0] for z in scores)),guard_upper=str(q[1]),decimal=float(q[1]),highest=[lab[q[2]],lab[q[3]]])
    L={i:val(greedy(r,i,25)) for i in live}
    R={i:val(greedy(f,i,25)) for i in live}
    scores=[3+L[i]+R[j] for i in live for d,j in f[i] if d==3]
    if not scores:return None
    # estimate branching entropy on recurrent state graph
    v=[1.0 if i in live else 0.0 for i in range(len(lab))]
    scale=0
    for _ in range(20):
        u=[sum(v[j] for d,j in f[i]) for i in range(len(lab))]
        m=max(u);v=[a/m for a in u];scale=m
    return max(scores),scale,len(lab)
def main():
    print('base',calc(BASE,True),flush=True)
    cand=[]
    for k in range(3,9):
        n=0
        for w in map(''.join,itertools.product(A,repeat=k)):
            if not '3' in w or not legal(w,BASE):continue
            q=calc(BASE+(w,))
            if q and q[0]<4.31178:
                cand.append((q[0],q[1],q[2],w));n+=1
        print('length',k,'screen passing',n,flush=True)
    uniq=sorted(cand,key=lambda x:(-x[1],len(x[3]),-x[0]))
    selected=[]
    for v in uniq[:40]:
        e=calc(BASE+(v[3],),True)
        if e and F(e['guard_upper'])<F('4.311774303383078314'):
            e['entropy_proxy']=v[1];selected.append(e)
    print('selected',[(x['bans'][-1],x['decimal'],x['entropy_proxy']) for x in selected],flush=True)
    open('screen.json','w').write(json.dumps(dict(screened=len(cand),exact=selected),indent=2)+'\n')
if __name__=='__main__':main()
