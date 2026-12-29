"""Alternating components on the circle throughout the four gaps."""
from functools import cache
from scope import LOW, DIGITS, Arm, pair
from levels import height, tails, F, json

@cache
def fixed(w,d):
    # The last digit d is repeated forever.
    v = w+d*32
    l,h = tails(v)
    p,q = 1/(LOW-l),1/(LOW-h)
    for k,e in enumerate(v[:len(w)+12]):
        i = int(e)
        if i+q+tails(v[k+1:])[1] >= LOW:
            return None
        p,q = 1/(i+q),1/(i+p)
    i = int(d)
    a,b = min(p,1/(i+q)), max(q,1/(i+p))
    if a<=1/(i+b) and 1/(i+a)<=b and i+b+tails(d*20)[1]<LOW:
        return l,h
    return None


def outer(graph,s):
    paths = {""}
    for depth in range(12):
        cells = []
        for w in paths:
            a,b = tails(w)
            cells.append((a,b,0,w))
            for e in (3,4):
                l,h = max(s-e-b,F(0)),min(s-e-a,F(1))
                if l<=h:
                    cells.append((l,h,1,w))
        cells.sort()
        split = set()
        for j,(_,b,c,w) in enumerate(cells):
            for l,_,d,u in cells[j+1:]:
                if l>b:
                    break
                if c!=d:
                    split.update((w,u))
        if not split:
            break
        paths -= split
        for w in split:
            paths.update(w+e for e in DIGITS if not graph.reason(w+e))
    else:
        raise AssertionError("not separated")
    groups = []
    for l,h,c,w in cells:
        assert 0<l<h<1
        if not groups or groups[-1][0]!=c:
            groups.append((c,[]))
        groups[-1][1].append(w)
    assert groups[-1][0]==groups[0][0]==1
    # One reflected run straddles the chosen cut of the coordinate circle.
    tail = groups.pop(0)[1]
    groups[-1][1].extend(tail)
    ks = [u for c,u in groups if c==0]
    rs = [u for c,u in groups if c==1]
    assert sorted(sum(ks,[]))==sorted(sum(rs,[]))==sorted(paths)
    other = [next(j for j,k in enumerate(ks) if u==k[::-1]) for u in rs]
    return ks,other,dict(depth=depth,cylinders=len(paths))


def side(words, right):
    candidates = []
    for w in words:
        for e in DIGITS:
            v = fixed(w,e)
            if v:
                candidates.append((v[0] if right else v[1],w,e))
    return (max if right else min)(candidates)


def representative(u,v,wrap):
    l,w,d = side(u,True)
    h,z,e = side(v,False)
    h += wrap
    a = max(tails(w)[1] for w in u)
    b = min(tails(z)[0] for z in v)+wrap
    assert l<a<b<h
    for q in range(1,500):
        r = l*q//1+1
        if F(r,q)<h:
            # An actual endpoint is irrational. Include the whole
            # outer interval between enclosing rational bounds.
            assert F(r+1,q)>=h and a<F(r,q)<b
            return str(F(r,q)),(w,d),(z,e)
    raise AssertionError("no small denominator")


def verify(graph,j):
    a,b = (height(*ab) for ab in pair(j))
    s = F(((a[1]+b[0])*10**7)//2,10**7)
    assert a[1]<s<b[0]
    ks,order,record = outer(graph,s)
    assert len(ks)==[6,8,10,8][j-1]
    rows = [representative(k,ks[(i+1)%len(ks)],int(i+1==len(ks)))
            for i,k in enumerate(ks)]
    return dict(**record, s=str(s), reflected_runs=order, representatives=rows)


def check():
    graph = Arm()
    return [verify(graph,j) for j in range(1,5)]


if __name__=="__main__":
    print(json.dumps(check(),indent=2))
