"""Discover local high-lambda context candidates in the B18 one-mark shift.

The early cut is relative to a DFA path. Its text alone is not a
necessary ban; validate_words independently tests uniform occurrences.
Even the final cut sets are tested in the actual restricted graph.
"""
import argparse,json,time
from collections import Counter,defaultdict
from fractions import Fraction as F
from functools import cache
from envelope import graph
B="1313 3131 21312 311131213 312131113 131212131 3121213 13111312121213 31113121212131113121212 131212121311131212".split()
L,R="11133","12132"
I=10**35
def recip(d,l,h):
    return I*I//(int(d)*I+h),-((-I*I)//(int(d)*I+l))
def interval(w,lh):
    for d in reversed(w): lh=recip(d,*lh)
    return lh
def join(E,side):
    G=defaultdict(list)
    for u,d,v,m in E:
        if side: u,v=v,u
        G[u].append((d,v,m))
    return G
def envelope(G,k=70):
    S={u:(I//4,4*I//5) for u in G}
    for _ in range(k):
        a={u:[recip(d,*S[v]) for d,v,_ in moves] for u,moves in G.items()}
        S={u:(min(x[0] for x in l),max(x[1] for x in l)) for u,l in a.items()}
    return S
def compact(W):
    C=set()
    for w in sorted(W,key=lambda w:(len(w),w)):
        if not any(w[i:j] in C for i in range(len(w)) for j in range(i+1,len(w)+1)):
            C.add(w)
    return sorted(C,key=lambda w:(len(w),w))
def cut(T,depth):
    E=graph(B,L,R)
    G=[join(E,1),join(E,0)]
    S=[envelope(g) for g in G]
    @cache
    def enclosure(i,w,s):
        return interval(w.replace('@','3'),S[i][s])
    Q=[('',u,'',v) for u,d,v,m in E if d=='3' and not m and
        (3*I+S[0][u][1]+S[1][v][1])*T.denominator>T.numerator*I]
    initial=len(Q); counts=Counter(); cut=set(); gray=set(); contextual=set(); mx=0
    while Q:
        a,u,b,v=Q.pop(); counts["visited"]+=1
        l,h=enclosure(0,a,u); r,s=enclosure(1,b,v)
        if (3*I+h+s)*T.denominator<=T.numerator*I:
            counts["safe"]+=1;continue
        w=a[::-1]+'3'+b
        if (3*I+l+r)*T.denominator>T.numerator*I:
            counts["necessary_leaves"]+=1;cut.add(w)
            if u[0]==v[0]=="R" and "@" not in w:contextual.add(u[1]+w)
            continue
        if len(a)==len(b)==depth:
            counts["ambiguous_leaves"]+=1;gray.add(w);mx=max(mx,3*I+h+s);continue
        if len(b)==depth or (len(a)<depth and h-l>=s-r):
            Q.extend((a+('@' if m else d),z,b,v) for d,z,m in G[0][u])
        else:
            Q.extend((a,u,b+('@' if m else d),z) for d,z,m in G[1][v])
    # Normalize left-arm leaves by reflection only when compiling both-arm bans.
    # Keep orientation for the raw receipt and for independent checking.
    need=compact(cut); safe=compact(cut|gray)
    return dict(target=str(T),depth=depth,initial=initial,counts=dict(counts),need=need,exhaust=safe,
        contextual=compact(contextual),ambiguous_upper=str(F(mx,I)),B=B,root=[L,R])
def cap(bans):
    if any(w in s for s in (L,R) for w in bans):return dict(rejects_entrance=True)
    try:E=graph(bans,L,R)
    except AssertionError:return dict(rejects_entrance=True)
    X,Y=[envelope(join(E,d)) for d in (1,0)]
    Z=[(3*I+X[u][1]+Y[v][1],u,v) for u,d,v,m in E if d=='3' and not m]
    c=max(Z)
    return dict(cap=str(F(c[0],I)),cap_approx=c[0]/I,states=len(X),critical=c[1:])
if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('target',type=F);p.add_argument('depth',type=int);a=p.parse_args()
    t=time.monotonic();j=cut(a.target,a.depth)
    for k in ('need','exhaust'):
        for z in (j[k],compact([w for w in j[k]+[v[::-1] for v in j[k]] if '@' not in w])):
            bs=B+[w for w in z if '@' not in w]
            j.setdefault(k+'_caps',[]).append(cap(bs))
    j['wall']=time.monotonic()-t
    print(json.dumps(j,indent=2))
