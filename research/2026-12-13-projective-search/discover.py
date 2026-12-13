"""Optional search for routes.txt. Proof checks only the selected words."""
import runpy

from scale import A, EPS, FINAL, HERE, J, Q, U, angles, legal, matrix, pull


def collect():
    fiber = runpy.run_path(str(HERE.parent/"2026-12-13-fiber-density"/"pressure.py"))
    root = 3, -4, -4, -3
    result = []
    visits = 0

    def search(x, y, current):
        nonlocal visits
        visits += 1
        if x and current == root and legal("11"+x+"2111") and legal("12"+y+A):
            if pull(matrix(x), J, matrix(y)) == J:
                result.append((x, y))
        if len(x)+len(y) >= 20:
            return
        left = abs(current[2]+2*current[3]) < 10
        for digit in "123":
            if not legal(("11"+x if left else "12"+y)+digit):
                continue
            nxt = fiber["step"](current, digit, left)
            if fiber["hits"](nxt):
                search(x+digit if left else x, y if left else y+digit, nxt)

    search("", "", root)
    assert (visits, len(result)) == (4057, 189)
    return result


def select(pool, copies, target, code):
    left, right = angles(code)
    err = EPS if code else Q(1, 10**7)
    ratio = Q(11, 10) if code else 100
    arcs = []
    for x, y in pool:
        for a, b in pool:
            u = x+"2111"+a+"2111"*copies
            v = y+A+b+A*copies
            _, q, _, s = matrix(v)
            l = target[0]/((s+q*left)**2-q*q*err)
            h = target[1]/((s+q*right)**2+q*q*err)
            if l < h:
                arcs.append((l, h, u, v))

    # Seek a large connected component, starting with the largest amplitudes.
    # Favor shorter returns. Remove words bypassed by a subsequent arc.
    arcs.sort(key=lambda row: (-row[1], row[2], row[3]))
    chain = []
    best = 0
    for l, h, u, v in arcs:
        if not chain or h < low:
            high = h
            chain = []
        if not chain or l < low:
            low = l
            while len(chain) >= 2 and chain[-2][0] <= h:
                chain.pop()
            chain.append((l, u, v))
            if high/low > best:
                best = high/low
                chosen = (low, high), [(x, y) for _, x, y in chain]
                if best >= ratio:
                    break
    return chosen


def generate():
    pool = collect()
    for k, l, h, codes in [
        (11, 233624230669, 267401227876, [0]),
        (14, 236438980436, 236441800436, [3, 3, 3, 2, 0]),
    ]:
        print("target", k, l, h)
        t = Q(l, U)/(1-FINAL[1])**2, Q(h, U)/(1-FINAL[0])**2
        copies = 8
        for code in codes:
            t, selected = select(pool, copies, t, code)
            print("stage", code, len(selected))
            for u, v in selected:
                print(u, v)
            copies = code


if __name__ == "__main__":
    generate()
