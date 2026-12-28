"""Second construction of each leaf list, by alternating greedy extensions."""
from fractions import Fraction as F
from functools import lru_cache


def independent(shape, ratio, max_width, bans, extra):
    def children(prefix):
        return [prefix+c for c in "123" if not any(b in prefix+c for b in bans)]

    @lru_cache(None)
    def extremal(context, which):
        v = context
        for i in range(extra):
            v = children(v)[-1 if (i+which)%2==0 else 0]
        x = F("0.792") if (extra+which)%2 else F("0.263")
        for c in reversed(v[len(context):]):
            x = 1/(int(c)+x)
        return x

    def endpoint(word, direction):
        x = extremal(word[-4:],(direction+len(word))%2)
        for c in reversed(word):
            x = 1/(int(c)+x)
        r = F(shape,1000)
        return 10**10*F(ratio,1000)*(1+r/2)**2*x/(1+r*x)

    pending = [""]
    leaves = []
    while pending:
        w = pending.pop()
        a = endpoint(w,0).__floor__()
        b = endpoint(w,1).__ceil__()
        if b-a > max_width:
            pending.extend(children(w))
        else:
            leaves.append((a,b))
    return sorted(leaves)
