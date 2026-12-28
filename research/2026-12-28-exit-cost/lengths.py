"""Small integer tests of the two interval unions and the terminal excess."""
from itertools import product


def check(cuts, sites, radii):
    stop = cuts[-1]
    forward = set()
    backward = set()
    for center, length in zip(sites, radii):
        start = min(center, stop)
        size = max(0, length - (center - start))
        forward.update(range(start, start + size))
        backward.update(range(start - size, start))
    excess = max([0] + [l - abs(x - stop) for x, l in zip(sites, radii)])
    assert len(backward - forward) <= len(forward)
    assert len({p for p in forward if p >= stop}) <= excess
    u_small = v_only = 0
    for j, (z, w) in enumerate(zip(cuts, cuts[1:])):
        u = any(sites[i] + radii[i] > z for i in range(j))
        v = any(sites[i] - radii[i] < z for i in range(j, len(sites)))
        gap = set(range(z, w))
        if not u:
            assert not forward & gap
        if v:
            assert gap <= backward
        u_small += (w - z) * u
        v_only += (w - z) * (v and not u)
    assert v_only <= u_small + excess
    return v_only > u_small, v_only == u_small + excess and excess > 0


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("enable assertions")
    for cuts in ((0, 1, 2, 3, 4, 5), (0, 0, 2, 3, 3, 5)):
        sites = cuts[1:] + (5, 6, 7)
        count = need = tight = 0
        for radii in product(range(4), repeat=len(sites)):
            more, sharp = check(cuts, sites, radii)
            count += 1
            need += more
            tight += sharp
        print(cuts, count, need, tight)
