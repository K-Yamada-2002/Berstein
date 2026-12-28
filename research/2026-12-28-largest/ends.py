"""Identify both endpoints without importing the published decimal expansions."""
from fractions import Fraction as F

from largest import heights, matrix, survivors, tails

LO, HI = F("4.5210389"), F("4.5212653")
SEEDS = ("14","24","31313","23444","33444","43444","1213131213","1312131312")
BANS = set(SEEDS).union(w[::-1] for w in SEEDS)
LEFT = (("12121313","12121313"), ("13121213","13121213"))
RIGHT = (("1213444311","313121313111"), ("13123131","213131113131"))


def extremum(prefix, maximum):
    assert not any(w in prefix for w in BANS)
    # A verified infinite greedy continuation is extremal even if some
    # smaller subshift would have required pruning dead ends.
    n = max(map(len,BANS))-1
    w = prefix
    seen = {}
    state = (w[-n:],len(w)%2)
    while state not in seen:
        seen[state] = len(w)
        for d in ("1234" if maximum==(len(w)%2==0) else "4321"):
            if not any((w+d).endswith(ban) for ban in BANS):
                w += d
                break
        else:
            raise AssertionError("no continuation")
        state = (w[-n:],len(w)%2)
    k = seen[state]
    return w[:k],w[k:]


def same(x,y):
    a,b = x
    c,d = y
    n = max(len(a),len(c))+len(b)*len(d)
    return (a+b*n)[:n]==(c+d*n)[:n]


def algebraic(pair, r, m):
    # Periodic tail = (a-d+m sqrt(r))/(2c).
    p,q = F(3),F(0)
    for head,cycle in pair:
        a,b,c,d = matrix(cycle)
        assert c>0 and b>0 and (d-a)**2+4*b*c==r*m*m
        A,B,C,D = matrix(head)
        h,u = A*(a-d)+2*B*c,A*m
        f,v = C*(a-d)+2*D*c,C*m
        norm = f*f-r*v*v
        p += F(h*f-r*u*v,norm)
        q += F(u*f-h*v,norm)
    return p,q


def bracket(pair):
    x,y = (tails((a+b*90)[:90]) for a,b in pair)
    return 3+x[0]+y[0],3+x[1]+y[1]


def verify_left():
    # The word beginning at the marked position is one period.
    a,b = LEFT
    w = "3"+b[1][:-1]
    assert w=="31312121"
    assert w[::-1]==a[1] and w[1:]+w[0]==b[1]
    assert a[0]==a[1] and b[0]==b[1]
    mats = [matrix(w[i:]+w[:i]) for i in range(len(w))]
    assert min(v[1] for v in mats)==mats[0][1]==71
    assert algebraic(LEFT,103037,1)==(0,F(1,71))


def verify_right(pair, k=14, reference=LO):
    # Include all radius-k windows of the isolated witness except its
    # centre. At either end include a period of the homogeneous tail.
    (x,u),(y,v) = pair
    left,right = x+u*(2*k+2),y+v*(2*k+2)
    w = left[::-1]+"3"+right
    origin = len(left)
    def cap(seq,i):
        assert k<=i<len(seq)-k
        return heights(seq[i-k:i+k+1],k)[1]
    upper = max(cap(w,origin+i)
                for i in range(-len(x)-k-len(u),len(y)+k+len(v)+1) if i)
    # From a whole number of periods to arbitrarily many 2's, on
    # both sides. These account for every new nonconstant window.
    for p in (u,v):
        bridge = p*(2*k)+"2"*(2*k)
        m = 2*k*len(p)
        upper = max(upper,*(cap(bridge,i) for i in range(m-k,m+k)))
    assert upper < reference
    return upper


def main(verbose=True):
    assert len(BANS)==15
    for w in BANS:
        assert any(heights(w,i)[0] > HI for i in range(len(w)))
    low0,low1 = bracket(LEFT)
    high0,high1 = bracket(RIGHT)
    assert LO<low0<low1<F("4.521041")<F("4.521263")<high0<high1<HI
    words,counts = survivors(LO,HI,8)
    assert counts == [2,1,1,3,3,2,3,4]
    pairs = [(w[:8][::-1],w[9:]) for w in words]
    assert all(w[8]=="3" for w in words)
    assert pairs==[("12121313","13121213"),("12134431","13123131"),
                   ("12134443","13123131"),("12134444","13123131")]
    for i,(x,y) in enumerate(pairs):
        pair = extremum(x,i==0),extremum(y,i==0)
        if i in (0,2):
            target = LEFT if i==0 else RIGHT
            assert all(same(a,b) for a,b in zip(pair,target))
        else:
            assert bracket(pair)[0]>high1
    verify_left()
    assert algebraic(RIGHT,49321,24)==(F(4022948549368042,891673015189305),
                                        F(38461491992,891673015189305))
    upper = verify_right(RIGHT)
    if not verbose:
        return dict(counts=counts,competitors=["periodic",str(upper)])
    print("prefix counts",counts)
    print("local exclusions",len(BANS))
    print("right witness, off-centre upper bound",upper)
    for lo,hi in ((low0,low1),(high0,high1)):
        a,b = lo*10**30//1,hi*10**30//1
        assert a==b
        print("endpoint rounded down",a,"/ 10^30")


if __name__=="__main__":
    if not __debug__:
        raise SystemExit("Run without -O")
    main()
