from fractions import Fraction as F

P = "3131213311313122"
Q = "3131211123313121211211313122"
def block(n):
    w = P + Q * n
    return w[::-1] + "44" + w

def windows(s, r):
    ext = s[-r:] + s + s[:r]
    words = (ext[i:i+2*r+1] for i,d in enumerate(s) if d != '4')
    return {min(w,w[::-1]) for w in words}

def cf(s, z):
    for d in reversed(s):
        z = 1 / (int(d) + z)
    return z

def upper(w, I):
    r = len(w)//2
    return int(w[r]) + sum(max(cf(v,z) for z in I)
                            for v in (w[:r][::-1],w[r+1:]))

def k(z):
    return 4 + z + 1/(4 + z)

lo = F("4.498461954488373330162667")
hi = F("4.498461954488373330162668")
I = (F(1,5), F(5,6))
J = (F(16,69), F(69,85))
s = block(2)
assert len(s) == 146
t = ''.join(block(n) for n in (2,3,7,2,11,4))
for r, box, count, expected in (
  (10,I,56,F(219489323,48792094)),
  (8,J,52,F(1912127473,425062512)),
):
    words = windows(s,r)
    assert words == windows(t,r) and len(words) == count
    assert max(upper(w,box) for w in words) == expected < lo
p = (P+Q)[:38]
a,b = sorted(cf(p,z) for z in I)
assert a == F(2587355361724,9802931228925)
assert b == F(4128744852091,15642923444369)
assert lo < k(a) < k(b) < hi
print("52-class and 56-class audits, exact bracket: PASS")
