"""Small integer checks of the fold, signed changes of coordinates and (4)."""
from itertools import product
from math import gcd
from graphs import det, inputs, inverse, matrix, multiply, run


def check():
    graphs = list(inputs())
    crosses = 0
    for n in (4, 6, 8, 10, 12):
        sizes = {}
        for digits in product("12", repeat=n):
            w = "22"+"".join(digits)+"22"
            P = w+"1112"+w[::-1]
            a,b,c,d = matrix(w)
            m = c+2*d
            v = a+2*b
            assert gcd(m,v)==1
            codes = sizes.setdefault(m,set())
            assert v not in codes
            codes.add(v)
            assert matrix(P)==(2*v*v,2*v*m+1,2*v*m-1,2*m*m)
            for _,edges,o in graphs:
                for word in (P+"2",P[::-1]+"2"):
                    assert run(edges,o,word)==o
            for e in (1,-1):
                T = (m*m,e,0,m*m)
                p = P[::e]
                assert multiply(T,matrix(p[::-1]+"2"))==multiply(matrix(p+"2"),T)
                W = matrix(w+("2" if e==-1 else ""))
                a,_,c,_ = W
                q = e*det(W)
                H = multiply(W,multiply(T,inverse(W)))
                assert H==(m*m-q*a*c,q*a*a,-q*c*c,m*m+q*a*c)
                for U,V in (("21","11"),("2","12")):
                    M = multiply(matrix(V),multiply(H,inverse(matrix(U))))
                    assert gcd(*M)==1
                    assert det(M)==(-1)**(len(U)+len(V))*m**4
                    crosses+=1
        count,peak = len(sizes),max(map(len,sizes.values()))
        assert sum(map(len,sizes.values()))==2**n and peak>=2
        if n==4:
            assert sizes[1045]=={matrix(z+"2")[1] for z in ("22211222","22221122")}
        print(n,count,peak)
    print("changes",crosses)


if __name__=="__main__":
    if not __debug__:
        raise SystemExit("enable assertions")
    check()
