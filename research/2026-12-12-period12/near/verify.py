"""Reproduce the two-sided gap bounds and the exact matched-return identities."""
from fractions import Fraction as F
from itertools import combinations, product
from math import ceil, floor
from pathlib import Path
import json
import os
import subprocess
import sys
import tempfile

HERE = Path(__file__).resolve().parent
GUARD = HERE.parents[1] / "2026-12-04-finite-guard"
S = 2**60
CASES = [
    (F(6, 5), "11", "1112", "2111", "1122", "2211"),
    (F(5, 4), "11", "11112", "12111", "11122", "12211"),
    (F(9, 7), "1", "2112", "2211", "2122", "2221"),
]


def matrix(w):
    a, b, c, d = 1, 0, 0, 1
    for k in map(int, w):
        a, b, c, d = b, a+k*b, d, c+k*d
    return a, b, c, d


def compose(m, n):
    a, b, c, d = m
    e, f, g, h = n
    return a*e+b*g, a*f+b*h, c*e+d*g, c*f+d*h


def adj(m):
    a, b, c, d = m
    return d, -b, -c, a


def image(m):
    a, b, c, d = m
    return sorted((a*x+b)/(c*x+d) for x in (F(1, 3), F(3, 4)))


def pairings():
    # Classify all exact binary witnesses at 21/5, including orientation.
    def words(n):
        return list(map("".join, product("12", repeat=n)))

    def intersect(x, y):
        return max(x[0], y[0]) <= min(x[1], y[1])

    reflection = -5, 6, 0, 5
    assert [(u,v) for u,v in product(words(2), repeat=2)
            if intersect(image(compose(reflection, matrix(u))), image(matrix(v)))] == [("11", "11")]
    t = compose(adj(matrix("11")), compose(reflection, matrix("11")))
    assert t == (-3, 4, 4, 3)
    pairs = [(u,v) for u,v in product(words(4), repeat=2)
             if intersect(image(compose(t, matrix(u))), image(matrix(v)))]
    assert pairs == [("1112","2111"), ("1122","2211"), ("2111","1112"), ("2211","1122")]
    assert all(compose(t, matrix(u)) == compose(matrix(v), t) for u,v in pairs)
    return pairs


def sample(which, low, high):
    bound = 100000 if which == 0 else 10000
    options = [".0000064", ".000001"] if which == 0 else [".000065", ".000012"]
    finder = ["./find", str(which), str(-float((low+high)/2)), *options]
    checker = ["./check", str(which), str(bound), str(floor(S*low)), str(ceil(S*high))]
    with subprocess.Popen(finder, stdout=subprocess.PIPE) as gen:
        proof = subprocess.run(checker, stdin=gen.stdout, capture_output=True, text=True)
        gen.stdout.close()
        proof.check_returncode()
        assert gen.wait() == 0
    return dict(parameter=[str(low), str(high)], **json.loads(proof.stdout))


def two_returns(which, s, first, second):
    # Squaring fixes the orientation. A nonzero commutator determinant
    # checks both off-diagonal entries in the eigenbasis of A.
    a, b = matrix(first*2), matrix(second*2)

    def det(m):
        return m[0]*m[3] - m[1]*m[2]

    assert min(a+b) > 0 and det(a) == det(b) == 1
    comm = det([v-w for v, w in zip(compose(a, b), compose(b, a))])
    assert comm == (-562500, 9437184, -5336100)[which]

    def box(w):
        a, b, c, d = matrix(w+"2222")
        return sorted((F(b, d), F(a+b, c+d)))

    right = ("11", "1112", "122")[which]
    y = box(right)
    z = s-y[1], s-y[0]
    below, above = box("1121"), box("1112")
    lo, hi = image(matrix("11"))
    assert lo < below[0] <= below[1] < z[0]-F(1, 2000)
    assert z[1]+F(1, 2000) < above[0] <= above[1] < hi
    return dict(A=a, B=b, commutator_det=comm, right_seed=right+"2222",
                min_separation="1/2000")


def renewal_checks(matrices):
    # Optional comparison with the analytic hypotheses in the 4.1 draft.
    interval = image(matrix("11"))
    squares = [compose(h, h) for h in matrices]
    maps = [compose(f, g) for f, g in product(squares, repeat=2)]
    spans = []
    rho, distortion = F(0), F(0)
    for a, b, c, d in maps:
        assert a*d-b*c == 1 and all(c*x+d > 0 for x in interval)
        lo, hi = [(a*x+b)/(c*x+d) for x in interval]
        assert interval[0] < lo < hi < interval[1]
        spans.append((lo, hi))
        for x in interval:
            rho = max(rho, 1/(c*x+d)**2)
            distortion = max(distortion, abs(2*c/(c*x+d)))
    assert all(b < c or d < a for (a, b), (c, d) in combinations(spans, 2))
    margins = []
    for i, j in ((0, 1), (2, 3)):
        c, d = maps[i][2:]
        e, f = maps[j][2:]
        lower = 2*abs(c*f-e*d)/(max(c*x+d for x in interval)*max(e*x+f for x in interval))
        margins.append(lower-4*distortion*rho)
    assert rho < F(1, 10**7) and min(margins) > F(29, 100)
    return dict(max_derivative=str(rho), min_margin=str(min(margins)))


def verify_example(which, s, v, left, right, second_left, second_right):
    u = "11"
    t = compose(adj(matrix(v)), compose((-s.denominator, s.numerator, 0, s.denominator), matrix(u)))
    root = "11/12" if which == 2 else "11/11"
    matrices = []
    for x, y in ((left, right), (second_left, second_right)):
        assert set(x+y) <= set("12")
        assert compose(t, matrix(x)) == compose(matrix(y), t)
        assert x[-1] == "2" and y[-1] == "1"
        assert (u+x).startswith("11") and (v+y).startswith(root.split("/")[1])
        matrices.append(compose(matrix(u), compose(matrix(x), adj(matrix(u)))))
    a,b,c,d = matrices[0]
    assert abs(a*d-b*c) == 1
    assert 1 < d-b*F(1, 2) <= d and d*d < 1000
    bans, threshold = ("131,32313,31323", F("4.19761")) if which==0 else ("131", F("4.2164"))
    assert threshold < 3+s-F("0.0011")
    for entry in ("finite-guard.py", "check-directed.mjs"):
        cmd = [sys.executable, "-B"] if entry.endswith("py") else ["node"]
        report = json.loads(subprocess.check_output(
            [*cmd, GUARD/entry, str(threshold), "12", root, bans], text=True))
        assert report["passed"] and report["root"] == root.split("/")
        assert len(report["near"]) == 24

    def step(p):
        return (a*p-c)/(d-b*p)

    p = F(0)
    meshes = []
    for _ in range(3):
        assert 0 <= p <= F(1, 2)
        meshes.append(sample(which,p,p))
        p = step(p)
    r = F(4,10**7)
    low, high = p-r, p+r
    assert 0 < low <= high < F(1,2)
    assert all(low <= step(t) <= high for t in (low, high))
    meshes.append(sample(which,low,high))
    return dict(center=str(3+s), roots=root, guard=str(threshold), bans=bans,
                returns=two_returns(which, s, left, second_left),
                renewal_hypotheses=renewal_checks(matrices),
                matrices=matrices, meshes=meshes,
                witnesses=sum(m["positive"]+m["negative"] for m in meshes))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    os.environ.pop("PYTHONOPTIMIZE", None)
    with tempfile.TemporaryDirectory() as work:
        os.chdir(work)
        for name in ("find", "check"):
            subprocess.run([os.environ.get("CXX","c++"), "-std=c++17", "-O3",
                            HERE/(name+".cpp"), "-o", name], check=True)
        print(json.dumps(dict(fiber=pairings(),
                              tests=[verify_example(i, *m) for i,m in enumerate(CASES)]), indent=2))
