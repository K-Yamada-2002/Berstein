"""Eight or nine extra digits at 41/10, with arbitrarily deep sharp examples."""
from fractions import Fraction as F
from pathlib import Path
import sys
import json

sys.path.insert(0,str(Path(__file__).resolve().parent.parent/"2026-12-28-locks"))
from eight import recover


def traces(z,i,x="",y=""):
    """After the last live vertex, including the option of stopping there."""
    read = z["feasible"](*z["V"][i])
    assert read in (True,False)
    yield (read,x,y) if read else (read,y,x)
    for k,side,j in z["edges"][i]:
        assert read==side
        if j not in z["G"]:
            yield from traces(z,j,x+k if side else x,y if side else y+k)


def factor(z,h,state,x):
    # Coefficientwise minorant of the h-digit suffix continuant matrix.
    assert h>=0
    w = "1"*h
    if h and state.endswith("2"):
        w = w[:-1]+"2"
    a,b,c,d = z["matrix"](w)
    return c*x+d+((a*x+b)/4 if len(state)>h else 0)


def early(z):
    # Mark precisely the first prefixes having live continuations
    # but no accepted ones, before the fourteen-digit seeds.
    def compatible(u,v):
        return any(a.startswith(u) and b.startswith(v) for _,a,b in z["ok"])

    def crossing(i,u,v):
        if min(len(u),len(v))>=14:
            assert (i,u,v) in z["ok"]
            return
        for k,left,j in z["G"][i]:
            x,y = (u+k,v) if left else (u,v+k)
            if compatible(x,y):
                yield from crossing(j,x,y)
            else:
                yield j,u,v,x,y

    def stop(i,x,y):
        w = x[::-1]+"3"+y
        if any(k!=len(x) and a=="3" and
               z["window_height"](w,k)[0]>z["cap"]+F(1,100000)
               for k,a in enumerate(w)):
            return
        assert len(w)<=35
        yield z["feasible"](*z["V"][i]),x,y
        for k,left,j in z["edges"][i]:
            yield from stop(j,x+k if left else x,y if left else y+k)

    starts = list(crossing(0,"",""))
    found = 0
    ratios = []
    for i,u,v,a,b in starts:
        for left,x,y in stop(i,a,b):
            found += 1
            for n,limit in ((8,2),(9,4)):
                p,q,X = (u,v,x) if left else (v,u,y)
                if len(X)<n:
                    continue
                # The exhausted root is covered. Any uncovered root on the
                # other side must use at least one extra digit beyond q.
                assert len(X)-n<=len(p)
                ratio = F(z["matrix"](q+"1")[3],z["matrix"](X[:-n])[3])
                assert ratio>limit
                ratios.append(ratio)
    return dict(exits=[[x,y] for i,u,v,x,y in starts],stops=found,
                lower=str(min(ratios)))


def bounds(z):
    limits = {8:2,9:4}
    smallest = {d:F(100) for d in limits}
    counts = [0,0]
    longest = 0
    for i in z["G"]:
        for left,x,y in traces(z,i):
            counts[int(left)] += 1
            longest = max(longest,len(x))
            s,t,m = z["V"][i]
            if not left:
                s,t,m = t,s,z["inv"](m)
            _,_,c,d = m
            X = z["hull"](x)
            Y = z["hull"](y)
            k = int(y[:1] or "1")
            r0 = F(1,4) if t else F(0)
            beta = min((k+r)/(1+r*Y[1]) for r in (r0,F(1)))
            for n,limit in limits.items():
                h = n-len(x)
                gamma = max(abs(c*u+d)/factor(z,h,s,u) for u in X)
                ratio = 10*beta/gamma
                assert ratio>limit
                smallest[n] = min(smallest[n],ratio)
    assert longest==8
    return dict(stops=counts,longest=longest,
                lower={n:str(x) for n,x in smallest.items()})


def path(z,i,u,v):
    while u or v:
        row = z["G"][i]
        side = row[0][1]
        assert all(s==side for k,s,j in row)
        k = u[0] if side else v[0]
        i, = [j for digit,_,j in row if digit==k]
        if side:
            u = u[1:]
        else:
            v = v[1:]
    return i


def sharp(z):
    p,q = "211132221111111121","121122231123122"
    L,R = "1221321132221111111121","1121111111122231123122"
    i = path(z,0,p,q)
    assert any(p.startswith(u) and q.startswith(v) and path(z,j,p[len(u):],q[len(v):])==i
               for j,u,v in z["ok"])
    assert path(z,i,L,R)==i and len(L)==len(R)==22
    assert len(p)%2==0 and len(q)%2==1
    # One may get to i from any point of the accepted graph, then append
    # a full circuit so that only the two suffixes L and R matter.
    prev = {j:[] for j in z["reach"]}
    for j in prev:
        for k,side,t in z["G"][j]:
            prev[t].append(j)
    distances = {i:0}
    queue = [i]
    for j in queue:
        for t in prev[j]:
            if t not in distances:
                distances[t] = 1+distances[j]
                queue.append(t)
    assert len(distances)==len(prev)==875
    m = z["V"][i][2]
    assert m==(10,0,3,10)
    assert all(not side and k!="3" for k,side,j in z["G"][i])

    # Bound the ratios of the two pre-extension denominators.
    def reverse(w,a):
        t = z["matrix"](w[::-1])
        return sorted(z["act"](t,x) for x in (F(0),F(1)))[a]

    ratios = [[],[]]
    for u,v in ((p,q),(L,R)):
        for a in (0,1):
            for b in (0,1):
                r,s = reverse(u,a),reverse(v,b)
                for x in z["J"]:
                    rel = (1+(F(3,10)+s)*x)/(1+r*x)
                    ratios[0].append(rel*(3+r)/(3+s))
                    ratios[1].append(rel/(3+s))
    assert min(ratios[0])>F(1,2) and max(ratios[0])<2
    assert min(ratios[1])>F(1,4) and max(ratios[1])<F(1,2)

    # Bracket with true tails, both eventually constant.
    A,B = "33111111","311213212"
    dist = []
    peak = F(18,5)
    width = z["hull"]("1"*9)
    cap = F(409999,100000)
    assert z["safe"]+2*(width[1]-width[0])<cap
    for k in "12":
        xw,yw = A+k*24+"2"*16,B+"2"*16
        # For this seed F_q is decreasing; when its parity changes
        # both inequalities are exchanged.
        X,Y = z["hull"](xw),z["hull"](yw)
        margin = (z["act"](m,X[0])-Y[1] if k=="1" else Y[0]-z["act"](m,X[1]))
        assert margin>0
        dist.append(str(margin))
        for u,v in ((p,q),(L,R)):
            for old,new in ((u,xw),(v,yw)):
                w = old+new
                # sites strictly before this range have >=9 unchanged outward digits
                for j in range(len(old)-9,len(w)):
                    if w[j]=="3":
                        peak = max(peak,z["window_height"](w,j)[1])
    assert peak<cap
    assert max(z["hull"](w)[1]-z["hull"](w)[0] for w in (p,q))<F(1,10**6)
    return dict(p=p,q=q,cycle=[L,R],exits=[A,B],margins=dist,peak=str(peak),
                to_cycle=max(distances.values()),
                ratios=[[str(min(r)),str(max(r))] for r in ratios])


if __name__=="__main__":
    if not __debug__:
        raise SystemExit("enable assertions")
    z = recover()
    print(json.dumps(dict(bounds=bounds(z),early=early(z),sharp=sharp(z)),indent=2))
