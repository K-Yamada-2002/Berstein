"""Audit the literal finite tree and two small negative controls, using Fraction."""
from verify_cert import *
from itertools import product

ORIGIN=("1221111332322","1113211322323")
GREEDY=("122111133232231131131","11132113223231213")
GREEDY_CUT=tuple(map(Q,("4.343690255297551","4.343690255297645")))
PRIOR=("122111133111121213","1113211323111112121")

def words(w,d):
    if d==0:
        yield w
    else:
        for c in '123':
            if legal(w+c):
                yield from words(w+c,d-1)

def excluded(root,depth,band):
    P=[[ (bound(w,0)[0],bound(w,1)[1]) for w in words(w,d-len(w))] for w,d in zip(root,depth)]
    assert all(3+b+d<band[0] or band[1]<3+a+c for (a,b),(c,d) in product(*P))
    return len(P[0])*len(P[1])

def audit(source):
    D=json.loads(Path(source).read_text()); T=int(D['scale']);root=tuple(D['root'])
    assert root==ORIGIN and tuple(map(Q,D['band']))==W and D['rounds']>=1
    assert D['total'] in (4,6)
    counts=[0,0,0]
    max_hull=Q(0)
    def traverse(l,r,a,b,d,node):
        nonlocal max_hull
        assert a<b
        t,*payload=node
        if t=='split':
            h,A,B=payload;q=Q(h,T)
            assert a<q<b
            counts[0]+=1
            traverse(l,r,a,q,d,A);traverse(l,r,q,b,d,B)
        elif t=='move':
            u,v,N=payload
            assert u.startswith(l) and v.startswith(r) and 0<len(u)-len(l)<=4 and 0<len(v)-len(r)<=4
            assert len(u)+len(v)-len(l)-len(r)<=D['total'] and d
            lower=bound(u,0)[1]+bound(v,0)[1]+3
            upper=bound(u,1)[0]+bound(v,1)[0]+3
            assert (63*lower+(bound(u,1)[1]+bound(v,1)[1]+3))/64<=a
            assert b<=((bound(u,0)[0]+bound(v,0)[0]+3)+63*upper)/64
            counts[1]+=1
            traverse(u,v,a,b,d-1,N)
        else:
            assert t=='leaf' and not payload and not d
            counts[2]+=1
            widest=bound(l,1)[1]+bound(r,1)[1]-bound(l,0)[0]-bound(r,0)[0]
            max_hull=max(max_hull,widest)
    traverse(*root,*W,D['rounds'],D['tree'])
    print(dict(rounds=D['rounds'],splits=counts[0],moves=counts[1],leaves=counts[2],
               max_hull=float(max_hull)))
if __name__=='__main__':
    assert __debug__
    if len(B)==17:
        print("prior negative rectangles",excluded(PRIOR,(22,22),W))
        print("greedy negative rectangles",excluded(GREEDY,(22,22),GREEDY_CUT))
    for p in sys.argv[1:]:audit(p)
