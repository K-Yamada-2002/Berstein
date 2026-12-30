"""Independent endpoints on the gap at formula (4) of EMM."""
from examples import HERE, ends, gaps, survivors, heights, matrix, F, json

LO,HI = map(F,("4.5212920725","4.52129294702"))
NU = (("12134431","131312131311"),("13123122131312","12131312"))
MU = (("12134443113131","213131113131"), ("13123123313121","313111313121"))
N,K = 14,18


def head(p,l):
    return (p[0]+p[1]*(1+l//len(p[1])))[:l]


def orientation(pair):
    return head(pair[0],N)[::-1]+"3"+head(pair[1],N)


def changed(i):
    # One fixed parity and a fixed final K-letter context recur.
    u,v = NU[i]
    assert len(v)%2==0
    length = len(u)+len(v)+K
    back = head(NU[1-i],N)[::-1]+"3"
    z = head(NU[i],length)
    checked = []
    for j in range(N,length):
        for d in "1234":
            if (d<z[j] and j%2==0) or (d>z[j] and j%2==1):
                w = (back+z[:j])[-K:]+d
                q = max(heights(w,m)[0] for m in range(len(w)))
                assert q>HI
                checked.append(q)
    return [len(checked),str(min(checked))]


def polynomial(nu):
    a,b=ends.algebraic((NU[0],),49321,24)
    c,d=ends.algebraic((NU[1],),103037,1)
    a+=c-3
    assert b and d
    # Check distinct quadratic fields without needing squarefree factors.
    from math import isqrt
    for m in (49321,103037,49321*103037):
        assert isqrt(m)**2<m
    p,q=b*b*49321,d*d*103037
    u,v=nu
    assert v<a and b<0 and d<0
    def sign(x):
        return ((x-a)**2-p-q)**2-4*p*q
    assert (v-a)**2>p+q and sign(v)<0<sign(u)
    return [str(a),str(b),str(d)]


def check():
    nu,mu=map(ends.bracket,(NU,MU))
    assert LO<nu[0]<nu[1]<mu[0]<mu[1]<HI
    rows,counts=survivors(LO,HI,N)
    left,right=map(orientation,(NU,MU))
    assert len(rows)==5 and rows.count(left)==1
    greedy,_=gaps.automaton(ends.BANS,HI)
    matched=[]
    for w in rows:
        if w==left:
            continue
        assert w[N]=="3"
        pair=tuple(greedy(p,False) for p in (w[:N][::-1],w[N+1:]))
        if all(ends.same(x,y) for x,y in zip(pair,MU)):
            matched.append(w)
        else:
            assert ends.bracket(pair)[0]>mu[1]
    assert matched==[right]
    traces=[]
    for term in (NU,MU):
        pair=[]
        for _,period in term:
            a,b,c,d=matrix(period)
            assert a*d-b*c==1 and period[::-1] in period*2
            pair.append(a+d)
        traces.append(pair)
    assert traces==[[5330,321],[5330,5330]]
    return dict(counts=counts,tight=[left,right],
                lower=[changed(i) for i in range(2)],traces=traces,
                nu=polynomial(nu),
                mu=list(map(str,ends.algebraic(MU,49321,24))),
                decimals=list(map(gaps.decimal,(nu[0],mu[0]))),
                off=[str(ends.verify_right(p,reference=LO)) for p in (NU,MU)])


if __name__=="__main__":
    if not __debug__:
        raise SystemExit("enable assertions")
    print(json.dumps(check(),indent=2))
