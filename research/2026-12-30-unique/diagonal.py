"""All ordered competitors and a lower pressure bound on synchronized paths."""
from anchors import F,HERE,GRAPHS,anchors,follow,matrix,nextstep,bounds,Q
import json

P=10**12
M=999
N=1000
DIM={"cp35":256,"nine":255}  # thousandths


def past(w):
    a,b,c,d=matrix(w[::-1])
    return sorted((a*x+b)/(c*x+d) for x in (F(1,4),F(4,5)))


def check(b):
    # Shape of the coordinate linearizing cycle B.
    l,r=past("333")
    assert l<1/(b.D-b.p)<1/(b.d-b.P)<r


def compare(g,h,i,s,w):
    l,r=past(s)
    a,b=l.numerator,l.denominator*Q
    c,d=r.numerator,r.denominator*Q

    def below(x,y,z):
        if x>y: x,y=y,x
        return y<z or (x<z and N*(y-z)*(b+a*x)<M*(z-x)*(b+a*y))

    def above(x,y,z):
        if x>y: x,y=y,x
        return x>z or (y>z and N*(z-x)*(d+c*y)<M*(y-z)*(d+c*x))

    def node(i,m,u):
        x,y=bounds(m,h[i])
        return x-2,y+2,i,m,u

    def children(t):
        return [node(j,m,t[4]+k) for k,j,m in nextstep(g,t[2],t[3])]

    j=follow(g,i,w)
    x,y=bounds(matrix(w),h[j])
    x-=2
    y+=2
    assert x<y
    pending=[(node(i,matrix(""),""),)*2]
    n=hits=leaves=0
    while pending:
        u,v=pending.pop()
        n+=1
        assert n<5000,(i,s,w)
        uw=u[4].startswith(w)
        vw=v[4].startswith(w)
        if uw and vw:
            hits+=1
            continue
        if below(u[1],v[1],x) or above(u[0],v[0],y):
            leaves+=1
            continue
        if uw:
            assert w.startswith(v[4]),(i,s,w,u,v)
            u,v=v,u
        elif not vw and u[1]-u[0]<v[1]-v[0]:
            u,v=v,u
        assert len(u[4])<24,(i,s,w)
        group=children(u)
        assert group
        pending.extend((t,v) for t in group)
    assert hits>0
    return n,hits,leaves


def rowdata(name):
    rows={}
    for v in (HERE/"routes.txt").read_text().splitlines():
        k,i,s,*ws=v.split()
        assert k in GRAPHS
        if k!=name:
            continue
        a=int(i),s
        assert a not in rows and len(s)==3 and set(s)<=set("123")
        assert ws and len(set(ws))==len(ws)
        assert all(not y.startswith(x) for x in ws for y in ws if x!=y)
        rows[a]=tuple(ws)
    return rows


def weight(m,s,D):
    r=past(s)[1]
    u=m[1]*r+m[3]
    assert u>1
    # z/P <= u^(-D/500).  Integers suffice after clearing powers.
    p,q=F(D,500).as_integer_ratio()
    lhs=u.numerator**p
    rhs=u.denominator**p*P**q
    z,w=0,P
    while w-z>1:
        k=(w+z)//2
        if k**q*lhs<=rhs: z=k
        else: w=k
    assert 0<z and z**q*lhs<=rhs<(z+1)**q*lhs
    return z


def pressure(E,root):
    values={u:P for u in E}
    # Only the final inequalities need to hold. This iteration proposes weights.
    def images():
        return {u:sum(w*values[v] for v,w in row) for u,row in E.items()}
    for _ in range(220):
        y=images()
        values={u:P*v//y[root] for u,v in y.items()}
    assert min(values.values())>0
    y=images()
    # At d=D/1000 the arm weight is at least w/P.
    bound=min(y[u]//values[u] for u in E)
    assert bound>P
    return dict(factor=bound,weights={str(i)+"/"+s:t for (i,s),t in values.items()})


def test(name):
    _,b=anchors(name)
    check(b)
    g,h=b.g,b.h
    rows=rowdata(name)
    root=(b.i,"333")
    E={}
    sizes=[]
    for (i,s),words in rows.items():
        out=[]
        assert 0<=i<len(g)
        for w in words:
            assert w and set(w)<=set("123")
            sizes.append(compare(g,h,i,s,w))
            v=follow(g,i,w),(s+w)[-3:]
            assert v in rows
            l,r=past(s+w)
            x,y=past(v[1])
            assert x<=l<r<=y
            out.append((v,weight(matrix(w),s,DIM[name])))
        E[i,s]=out
    reach={root}
    for _ in E:
        reach|={v for i in reach for v,w in E[i]}
    assert reach==set(E)
    return dict(graph=name,dimension_milli=DIM[name],vertices=len(E),edges=len(sizes),max_nodes=max(s[0] for s in sizes),
                counts=list(map(sum,zip(*sizes))),**pressure(E,root))


if __name__=="__main__":
    print(json.dumps([test(k) for k in GRAPHS],indent=2))
