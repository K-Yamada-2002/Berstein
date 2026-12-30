"""Describe exactly the displacement component meeting a given rational point."""
import sys,json
from pathlib import Path
from itertools import combinations
from functools import lru_cache
from boxes import I,Q,PLACES,center,side,norm,value,normal,solve

HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent/"2026-12-30-unique"))
from anchors import matrix,model,GRAPHS,WORD,endpoint,greedy

START=(57167026842,120140811393,-27825822099)
FACETS=(("3111213","23111211",1),("3111213","23111212",-1),
        ("22133","1111323",-1),("22132","1111322",1),
        ("113231","1321121",-1),("1132322","13211213",1))
ACTIVE=(1,3,4,5)


def extremum(g,o,which,w,high):
    u,h=endpoint(g,which,o,w,high)
    a,b,c,d=matrix(WORD[u])
    assert a*d-b*c==1 and a+d>2 and c>0
    x=(a-d+I((a+d)**2-4).sqrt())/(2*c)
    a,b,c,d=matrix(h)
    x=(a*x+b)/(c*x+d)
    assert 4*x>1 and 5*x<4
    return x,h+":"+WORD[u]


def partition(name,start):
    g,o=model(name)
    which=GRAPHS[name]
    greedy(g,which)

    @lru_cache(maxsize=None)
    def branch(w,i):
        a,b=[extremum(g,o,which,w,hi)[0] for hi in (False,True)]
        assert a<b
        return w,i,a,b

    def children(node):
        w,i=node[:2]
        return [branch(w+str(d),j) for d,j in enumerate(g[i],1) if j>=0]

    front=[(branch("",o),)*2]
    leaves={}
    visits=0
    while front:
        a,b=front.pop()
        visits+=1
        assert visits<1000
        u,v=a[0],b[0]
        if side(start,a[2],b[3])>0:
            leaves[u,v,1]=(a[2],b[3],1)
        elif side(start,a[3],b[2])<0:
            leaves[u,v,-1]=(a[3],b[2],-1)
        else:
            if (a[3]-a[2]).h>(b[3]-b[2]).h:
                front.extend((p,b) for p in children(a))
            else:
                front.extend((a,p) for p in children(b))
    return visits,leaves


def plane(entries):
    return (tuple(normal(x,y) for x,y,s in entries),tuple(y-x for x,y,s in entries))


def slack(z,t):
    x,y,s=t
    return s*side(z,x,y)


def check(name,start=START,facets=FACETS,active=ACTIVE):
    g,o=model(name)
    def descriptions(w,v,s):
        return [extremum(g,o,GRAPHS[name],p,h)[1] for p,h in ((w,s<0),(v,s>0))]
    p=tuple(I(x)/10**12 for x in start)
    assert 2*norm(p)<1
    n,leaves=partition(name,p)
    assert all(k in leaves for k in facets)
    eq=[leaves[a] for a in facets]
    assert len(eq)==len(set(facets))==6
    pos=[j for j,t in enumerate(eq) if t[2]==1]
    neg=[j for j,t in enumerate(eq) if t[2]==-1]
    assert len(pos)==len(neg)==3
    A,_=plane([eq[i] for i in pos])
    B,_=plane([eq[i] for i in neg])
    r=solve(tuple(zip(*B)),tuple(sum(x) for x in zip(*A)))
    assert all(x>0 for x in r)
    kept=[]
    margin=Q
    for triple in combinations(range(6),3):
        A,b=plane([eq[i] for i in triple])
        z=solve(A,b)
        other=[slack(z,t) for j,t in enumerate(eq) if j not in triple]
        if any(w<0 for w in other):
            continue
        assert all(w>0 for w in other)
        assert 2*norm(z)<1
        for j,w in leaves.items():
            if j not in facets:
                u=slack(z,w)
                assert u>0
                margin=min(margin,u.l)
        kept.append((norm(z),z,triple))
    assert len(kept)==8
    for i in range(6):
        assert sum(i in t for x,z,t in kept)==4
    d,z,t=min(kept,key=lambda item:item[0].h)
    assert all(d<e for e,y,r in kept if r!=t)
    assert t==tuple(pos)
    N,_=plane([eq[j] for j in t])
    multipliers=solve(tuple(zip(*N)),(2*z[0],z[1],z[2]))
    assert all(m>0 for m in multipliers)
    assert len(set(active))==4
    y,e=center([eq[i] for i in active])
    chosen={facets[i] for i in active}
    for key,(X,Y,S) in leaves.items():
        if key not in chosen:
            assert S*(value(y,X)-Y)>e
    return dict(name=name,visits=n,leaves=len(leaves),facets=facets,
                endpoints=[descriptions(*f) for f in facets],
                recession=[x.floor() for x in r],
                other_lower=margin*10**PLACES//Q,
                vertices=[dict(active=k,norm=u.floor()) for u,v,k in kept],
                nearest=dict(active=t,z=[v.floor() for v in z],norm=d.floor(),
                             multipliers=[m.floor() for m in multipliers]),
                center=dict(active=active,z=[v.floor() for v in y],norm=norm(y).floor(),
                            separation=e.floor()))


if __name__=="__main__":
    print(json.dumps([check(k) for k in GRAPHS],indent=2))
