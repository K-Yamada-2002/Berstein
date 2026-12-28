"""Exact direct and annular entries for the minimax problem."""
from fractions import Fraction as F
from hashlib import sha256
from pathlib import Path

from entry import BASE, background, competitors, intervals
from thirds import (HEADS, N, RHO, Z, Flexible, Table, centre, geom, guaranteed, guard,
                    intervals as fixed, raw, read, value)

HERE = Path(__file__).resolve().parent
LOW = F("4.4279435174978093")
HIGH = F("4.4279435174978094")
LOCAL = list(map(F, ("4.42789","4.4279434","4.42794351681")))
BELOW = F("4.42794351749780933048781183731043694645")
LEFT = F("4.519448969992235287")
RIGHT = F("4.519448969992235303")
LINE = [(F(l),F(h)) for l,h in [
    ("4.50985","4.5194487648"),
    ("4.519448764887","4.519448969992"),
    ("4.519448969992","4.5194489699961314"),
    ("4.51944896999613157","4.51944897102332"),
    ("4.519448971023363","4.52")]]


def path(t,file,start,stop,mutable=False):
    buf = (HERE/file).read_bytes()
    cost = exceptions = count = 0
    front,margin = start,F(1)
    for line in buf.decode("ascii").splitlines():
        x,y,r,s,u = line.split()
        read_bands = intervals if mutable else fixed
        (l,h), = [(a,b) for a,b,i,j,k in read_bands(t,x,y)
                  if (i,j,k)==(int(r),int(s),int(u))]
        assert l<front<h, (file,count,l,front,h)
        if mutable:
            assert t.memory==1
            x,y = x[:-1],y[:-1]
        c,cs = competitors(t,x,y)
        cost = max(cost,c)
        exceptions += cs.count(0)
        margin = min(margin,front-l,h-front)
        front = h
        count += 1
    assert cost < (BASE if mutable or file=="direct.txt" else BELOW) and front>stop
    return dict(sha256=sha256(buf).hexdigest(), entries=count, exceptions=exceptions,
                cost=str(cost), margin=str(margin), reach=str(front))


def annulus(t,i,l,h):
    a,b = HEADS[i]
    assert len(a)%2==len(b)%2==1
    T = centre(a,b)
    assert l<T<h
    file = f"shell{i}.txt"
    templates = list(read(file))
    best = max(guard(t,a,b,templates))
    assert best < LOCAL[i] < LOW
    first = front = None
    for hint in templates:
        u,v = guaranteed(t,a,b,hint)
        assert 0<u<v
        if first is None:
            first = v
        else:
            assert u<front<v
        front = u
    assert first*RHO*RHO>front
    assert T-RHO*RHO*RHO*RHO*first<l and T+RHO*RHO*RHO*RHO*RHO*first>h
    return dict(sha256=sha256((HERE/file).read_bytes()).hexdigest(), entries=len(templates),
                constant=str(T.a), sqrt13=str(T.b), cost=str(best))


def positive():
    t,u = Table(),Flexible()
    assert t.labels[3]=="2" and t.edges[3][1]==3
    assert all(t.branch(i,"2" if row[1]==3 else "12")[1]==3
               for i,row in enumerate(t.edges))
    assert BASE**2<F(36*1495,53**2)<LOW**2<HIGH**2
    assert 0<Z<1 and Z==value(raw("3"),Z) and N==4
    m = geom(-RHO)
    assert m[1]>0 and all(c*m[1]==d for c,d in zip(raw("3"),m))
    paths = [path(u,f"line{i}.txt",l,LEFT if i==2 else h) for i,(l,h) in enumerate(LINE)]
    paths.append(path(u,"after.txt",RIGHT,LINE[2][1]))
    assert LINE[2][0]<LEFT<RIGHT<LINE[2][1] and LOW<BELOW<HIGH
    assert LINE[-1][-1]==F("4.52")
    direct = path(t,"direct.txt",F("4.1"),LINE[0][0])
    shells = {}
    for i,j in enumerate([0,None,2,1]):
        l,h = LINE[i][1],LINE[i+1][0]
        if j is None:
            assert h<=l
        else:
            shells[str(j)] = annulus(u,j,l,h)
    return dict(background=background(), direct=direct, paths=paths, shells=shells)


if __name__=="__main__":
    if not __debug__:
        raise SystemExit("Run without -O")
    import json
    print(json.dumps(positive(),sort_keys=True,indent=2))
