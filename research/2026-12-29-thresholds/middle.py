"""An isolated marked family at 431/100. No search code needed for the proof."""
from hashlib import sha256
from positions import ADJ, HERE, triggers, occurrences, step, json, sys
from positions import extremal
from ceilings import interval
from itertools import product

X,Y = "1123","12112"
BRIDGE = X[::-1]+"3"+Y
A,B = 31,15
M = (110,14,-15,89)
R = (-100,131,0,100)


def mat(z):
    a,b,c,d = 1,0,0,1
    for e in map(int,z):
        assert 1<=e<=3
        a,b,c,d = b,a+b*e,d,c+d*e
    assert a*d-b*c==(-1)**len(z)
    return a,b,c,d


def mul(L,P):
    a,b,c,d = L
    e,f,g,h = P
    return a*e+b*g,a*f+b*h,c*e+d*g,c*f+d*h


def same(u,v):
    return u==v or u==tuple(-x for x in v)


def floor_weight(z):
    # Largest integer m with m/1e9 <= (c+d)^(-13/50).
    _,_,c,d = mat(z)
    scale = 10**9
    right = scale**50
    a,b = 0,scale
    while b-a>1:
        n = (a+b)//2
        if n**50*(c+d)**13<=right:
            a = n
        else:
            b = n
    assert a**50*(c+d)**13<=right<b**50*(c+d)**13
    return a


def bridge(words):
    # Independent of all prefix memory in Graph. Step on the 34
    # ordinary states, keeping a suffix with its actual initial state.
    sites,_ = triggers()
    def read(i,w):
        hits = []
        for n,d in enumerate(w):
            if (i,w[n:n+9]) in sites:
                hits.append(n)
            i = ADJ[i][int(d)-1]
            assert i>=0
        return i,hits
    def edge(i,w,j,hit):
        assert len(w)>=9 and read(i,w)==(j,hit)
        return (step(i,w[:-8]),w[-8:]),w[:8]
    mid,init = edge(A,BRIDGE,B,[1])
    count = 0
    blocks = []
    for at,j,head in ((A,0,{init}),(B,1,set())):
        suffix = set() if at==A else {mid}
        for pair in words:
            w = pair[j] if j else pair[j][::-1]
            v,p = edge(at,w,at,[])
            suffix.add(v)
            head.add(p)
        for (i,u) in sorted(suffix):
            for w in sorted(head):
                assert not read(i,u+w)[1]
                count += 1
        blocks.append((len(suffix),len(head)))
    return dict(borders=blocks,comparisons=count)


def free_choices(g,labels,u):
    # Tails on the appropriate side of the mark may leave the loop
    # family. They still lie in the same component with no other site.
    small = extremal(g,[u],"",True)
    big = extremal(g,[u],"",False)
    low,high = zip(*(interval(w) for w in labels))
    a = interval(small[0]+small[1]*2)[1]
    b = interval(big[0]+big[1]*2)[0]
    assert 5000*(min(low)-a)>1 and 5000*(b-max(high))>1
    return dict(small=small,big=big,lo=str(min(low)),hi=str(max(high)))


def binary(g):
    # Every binary expansion can extend in either direction at the 2-loop,
    # adding a fixed string of twos at the join.
    base = g.run(16,"222")[0]
    assert base==37 and g.run(base,"2")[0]==base
    reach = [base]
    for i in reach:
        for d in "12":
            j = g.run(i,d)[0]
            assert j in g.live
            if j not in reach:
                reach.append(j)
        assert g.run(i,"222")[0]==base
    mass = sum(10**7//sum(mat(w)[2:]) for w in product("12",repeat=5))
    assert mass>10**7
    return dict(states=len(reach),fifths=mass)


def second(g,words):
    a,b = "3322312233","11311213311311"
    dual = M[3],-M[2],-M[1],M[0]
    assert same(mul(R,mat(X+a)),mul(mat(Y+b),dual))
    assert {30,41,42,52,59}<=g.live
    assert g.run(30,a[::-1]+BRIDGE+b,True)==(42,[len(a)+9])
    assert g.run(52,b[::-1]+BRIDGE[::-1]+a,True)==(41,[len(b)+10])
    for u,v in words:
        assert same(mul(dual,mat(u[::-1])),mul(mat(v[::-1]),dual))
        assert g.run(30,u)==(30,[])
        assert all(g.run(z,v[::-1]) in ((42,[]),(59,[])) for z in (42,59))
    # Interchanging two blocks preserves length on each stream.
    (u,v),(w,z) = words[:2]
    assert u+w!=w+u and v+z!=z+v
    return dict(first=a,second=b,dual=dual,switches=(words[0],words[1]))


def verify():
    raw = (HERE/"returns.txt").read_bytes()
    words = [tuple(line.split()) for line in raw.decode("ascii").splitlines()]
    assert words==sorted(set(words)) and len(words)==187
    assert same(mul(R,mat(X)),mul(mat(Y),M))
    assert M[0]*M[3]-M[1]*M[2]==10000
    G,links = occurrences()
    assert (41,52) in links[A,BRIDGE[1:]]
    assert G.run(41,BRIDGE,True)==(52,[9])
    for x,y in words:
        assert same(mul(M,mat(x)),mul(mat(y),M))
        assert G.run(41,x[::-1])==(41,[])
        assert G.run(52,y)==(52,[])
    sides = []
    for j in (0,1):
        labels = sorted(pair[j] for pair in words)
        assert not any(b.startswith(a) for a,b in zip(labels,labels[1:]))
        assert min(map(len,labels))==18 and max(map(len,labels))==32
        mass = sum(floor_weight(w) for w in labels)
        assert mass>10**9
        sides.append(dict(n=len(labels),weight=mass,min_word=min(labels,key=len),
                          exits=free_choices(G,labels,52 if j else ~41)))
    return dict(sha256=sha256(raw).hexdigest(),matrix=M,sides=sides,checks=bridge(words),
                binary=binary(G),other=second(G,words))


if __name__=="__main__":
    if not __debug__:
        raise SystemExit("enable assertions")
    data = verify()
    out = json.dumps(data,indent=2)+"\n"
    if sys.argv[1:]==["--print"]:
        print(out,end="")
    else:
        assert len(sys.argv)==1 and (HERE/"middle.json").read_text()==out
        print(data)
