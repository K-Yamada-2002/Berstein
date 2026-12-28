"""Verify the two finite families with 8n+4 and 8n+7 matches."""
from itertools import product

from locked import F, A, W, T, rotate, radical, lower, matrix
import cuts
from cuts import span, excluded, greedy, cap

V = rotate(W,5)
P,Q = "113231","3313"
B = "1132321322132223122312212312132"
L,R = "23133231","21323313"
UP = F("4.1273712970176547")
SMALL = F("4.12737127335")
ERROR = F(2,10**11)


def odd(n):
    return V*n+V[:-1]


def even(n):
    return W*n+"3313"


def enclosure(x,w,y,i):
    a,b = span(w[:i][::-1]+x)
    c,d = span(w[i+1:]+y)
    return int(w[i])+a+c, int(w[i])+b+d


def exits():
    # Read at either end through the first mismatch, in the outgoing order.
    assert W not in (W*2)[1:-1] and W[::-1] not in W*2
    assert V=="13233132" and L==V[::-1] and R==rotate(W,4)
    assert W[4]==W[7]=="2"
    for n in range(1,4):
        assert even(n) == (W*(n+1))[:8*n+4]
        assert odd(n) == (W*(n+2))[5:5+8*n+7]
        assert even(n)[:6][::-1]=="123133"
        assert even(n)[7:]=="23313"+R*(n-1)
        assert odd(n)[:8*n+1][::-1]=="1"+L*n
        assert odd(n)[8*n+2:]=="23313"
        assert even(n)[6]==odd(n)[8*n+1]=="3"
    assert A*radical(61)[1]<F("4.127368")
    assert matrix(L)[0]+matrix(L)[3]==matrix(R)[0]+matrix(R)[3]==1523
    for j in range(8):
        v=(rotate(W,j)*2)[:14]
        for w in (v,v[::-1]):
            a,b=span(w)
            assert b-a<ERROR
    # The comparisons use only the first 12 matching digits at the ends.
    assert odd(1)[-12:]==even(1)[-12:]
    comparisons=[greedy(even(1),"",Q,False,T),
                 greedy(even(1)[::-1],"",P,True,T)]
    # Maximum on the left for 8n+7.
    comparisons.append(greedy(odd(2)[::-1],B,P,False,UP))
    # At length 15 two earlier tests are needed.
    w=odd(1)
    for d,e in product("123",repeat=2):
        if d+e!="13":
            assert excluded(w[::-1]+"1"+d+e,SMALL)
    for d,e,f in product("123",repeat=3):
        y="3"+d+e+f
        if y!=Q:
            assert enclosure("113",w,y,9)[0]>SMALL
    comparisons.append(greedy((w+Q)[::-1],B,P,False,SMALL))
    # Internal sites of the exits, including their arbitrarily far truncations.
    safety=[cap(even(1),"",Q,"3"),cap(even(1)[::-1],"",P,"1132"),
            cap(odd(1)[::-1],B,P,"1132")]
    assert max(safety)<F("4.1271")
    print("improvements",comparisons,"safety",lower(max(safety)))


def finite(n,is_odd):
    w,x,i=(odd(n),B+P*20,8*n+1) if is_odd else (even(n),P*20,6)
    y = Q*30
    lo,hi=enclosure(x,w,y,i)
    second=max(enclosure(x,w,y,k)[1] for k in range(len(w)) if k!=i)
    assert F("4.127371")<lo<hi<T and second<lo and lower(lo)==lower(hi)
    print("length",len(w),"peak",i,"floor",lower(lo),"other below",lower(second+F(1,10**35)))
    return lo,hi


def single(u,x,skip):
    # Exact periodic past is enclosed at each of the last 8 positions.
    # To bound sites other than the distinguished one, include the preceding copy.
    w=u*14
    return max(enclosure("",w,x,len(w)-i)[1] for i in range(1,17) if i!=skip)


def run():
    cuts.R,cuts.LOOK,cuts.COPIES=32,30,32
    exits()
    c1,c2=[finite(n,True) for n in (1,2)]
    d1,d2=[finite(n,False) for n in (1,2)]
    assert c1[1]<SMALL<c2[0] and UP<d2[0]<d1[0]
    bounds=[single(L,B+P*20,0),single(R,Q*30,6),
            single(W[::-1],P*20,7),single(R,Q*30,0)]
    assert max(bounds[:2])+ERROR<c2[0]
    # D infinity and R from the exact computations in locked.py.
    r=F(10196,6519)+A*radical(61)[1]/2+radical(2805)[1]/106
    d=F(6335275,3069957)+A*radical(61)[0]/2+radical(26)[0]/99836
    assert r<UP and max(bounds[2:])+ERROR<d
    print("caps for comparisons",*(lower(x+F(1,10**35)) for x in bounds))
    # Already 16 matching digits before a right deviation have this consequence.
    low=3+span((R*2)[:-6][::-1])[0]+span("23313"+Q*12)[0]
    assert low>F("4.12737129691780")
    print("after sixteen",lower(low))


if __name__=="__main__":
    if not __debug__:
        raise SystemExit("enable assertions")
    run()
