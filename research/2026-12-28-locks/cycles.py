"""Surviving cycles when only even heights are bounded by 4.099999."""
from collections import defaultdict
from functools import lru_cache

D = 1 << 60
P = (4099999 * D + 999999) // 1000000
B = (41 * D) // 10
J = (5 * D // 19, (19 * D + 23) // 24)
DIGITS = "123"
PERIODS = ("3331", "323111", "32122121", "31212212")


def improve(d, t):
    return DIGITS[:int(d)-1] if t else DIGITS[int(d):]


def apply(w, endpoints):
    lo, hi = endpoints
    for d in w[::-1]:
        a = D * int(d)
        lo, hi = D*D//(a+hi), -((-D*D)//(a+lo))
    return lo, hi


@lru_cache(90000)
def hull(w):
    return apply(w[:1], hull(w[1:])) if w else J


def admissible(w,t):
    return all(d != "3" or (t+len(w)-1-i)%2 or
               3*D + hull(w[:i][::-1])[0] + hull(w[i+1:])[0] <= P
               for i, d in enumerate(w))


def keep(w, t, d):
    if not admissible(w+d,t):
        return False
    lo, hi = hull(w)
    if P + hi-lo >= B:
        return True
    for e in improve(d, t):
        for f in DIGITS:
            u = e+f
            # The all-3 tail has no height near B beyond u.
            if any(a == "3" and
                   3*D + hull((w+u[:i])[::-1])[1] + hull(u[i+1:]+"3"*18)[1] >= B
                   for i, a in enumerate(u)):
                continue
            for j, a in enumerate(w):
                if a != "3" or (len(w)-j+t) % 2:
                    continue
                r = w[j+1:]
                right = hull(r+u+"3"*18)[1]
                upper = min(P + right - hull(r+d)[0],
                            3*D + right + hull(w[:j][::-1])[1])
                if upper >= B:
                    break
            else:
                return False
    return True


def components(vertices, edges):
    graph, back = defaultdict(list), defaultdict(list)
    for t, w in edges:
        v, u = (t, w[:-1]), (1-t, w[1:])
        graph[v].append(u)
        back[u].append(v)
    finished, seen = [], set()
    for v in vertices:
        stack = [(v, False)]
        while stack:
            u, leave = stack.pop()
            if leave:
                finished.append(u)
            elif u not in seen:
                seen.add(u)
                stack.append((u, True))
                stack.extend((x, False) for x in graph[u])
    cc = {}
    for v in reversed(finished):
        if v in cc:
            continue
        queue = [v]
        cc[v] = v
        for u in queue:
            for x in back[u]:
                if x not in cc:
                    cc[x] = v
                    queue.append(x)
    assert set(cc) == vertices
    return cc


def main():
    # Beyond ef the right arm is 333... and the left arm lies in J.
    assert 3*D + J[1] + hull("3"*18)[1] < B
    words = {(t, d) for t in (0, 1) for d in DIGITS}
    for k in range(1, 16):
        edges = {(t, w+d) for t, w in words for d in DIGITS
                 if (1-t, w[1:]+d) in words and keep(w, (t+k) % 2, d)}
        cc = components(words, edges)
        words = {(t, w) for t, w in edges if cc[t, w[:-1]] == cc[1-t, w[1:]]}
        print(k, len(edges), len(words))
    predicted = {(i % 2, (p*6)[i:i+16]) for p in PERIODS for i in range(len(p))}
    assert words == predicted
    assert len(words) == len({(t, w[:-1]) for t, w in words}) == 26
    print("cycles", *PERIODS)


if __name__ == "__main__":
    main()
