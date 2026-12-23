from fractions import Fraction as F

WORD = tuple(map(int, "3231321131211231323"))
PAD = (3, 2, 3, 1)
START = [2*k*k+66*k for k in range(26)]

def island(z):
    return WORD[z] if 0 <= z < len(WORD) else PAD[z % 4]

def digit(j, starts):
    patches = [s for s in starts if s <= j < s+len(WORD)]
    assert len(patches) <= 1
    return island(j-patches[0]) if patches else PAD[j%4]

def windows(n, r, starts=START):
    return {s for s in starts if n-r < s+len(WORD) and s <= n+r}

def equiv(n, r, z, starts=START):
    return all(digit(n+j,starts)==island(z+j) for j in range(-r,r+1))

def upper(n, starts=START):
    def tail(sign):
        data=[digit(n+sign*j,starts) for j in range(1,25)]
        def f(x):
            for j in reversed(data):x=1/(j+x)
            return x
        return max(f(F(0)),f(F(1)))
    return digit(n,starts)+tail(-1)+tail(1)

marks={s+8 for s in START}
seen=[0,0,0]
top=F(0)
for n in range(24,START[-1]):
    w=windows(n,24)
    assert len(w)<=1
    z=n-next(iter(w)) if w else -28+n%4
    assert equiv(n,24,z)
    if n in marks:
        seen[0]+=1; assert z==8
    else:
        seen[1 if w else 2]+=1
        h=upper(n); assert h<=F(422,100)
        top=max(top,h)
for k in range(24):
    for r in (0,k,24,48+2*k):
        assert equiv(START[k]+8,r,8)
# Breaking phase at the second start changes a certified reference window.
bad=START.copy(); bad[1]+=1
assert not equiv(bad[1]+8,24,8,bad)
# Reducing the separation to 64 permits one strip to see two copies.
assert windows(41,24,[0,64])=={0,64}
print("fixed windows (mark, patch nonmark, background):",seen)
print("largest tested rational nonmark upper bound < 4.22:",top<F(422,100))
print("96 growing windows pass; phase and separation mutations distinguished")
