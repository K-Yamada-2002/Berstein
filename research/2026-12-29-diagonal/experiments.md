# Finite checks and scope

29 December 2026 UTC. Source `49f613632e683515bd2482cfe814959d6668513c`
and the files here. The pinned upstream is unchanged at
`3d149dc34f94e67fee0bd2a9a51642a9ba8fd537`. Local Python 3.12.2,
one process at a time. No new table search and no interval
registry or figure change.

```sh
set -eo pipefail
d=research/2026-12-29-diagonal
m=research/2026-12-28-double-430
a=research/2026-12-28-rational-dimension
(ulimit -t 60 && python3 -BS "$m/arms.py") | diff -u "$m/arms.json" -
(ulimit -t 20 && python3 -BS "$d/core.py") | diff -u "$d/core.json" -
(ulimit -t 14 && python3 -BS "$d/threshold.py") | diff -u "$d/threshold.json" -
(ulimit -t 12 && python3 -BS "$a/check_examples.py")
python3 -BS - "$a/examples.json" <<'PY'
import json,sys
q={}
for row in json.load(open(sys.argv[1])):
    for pair in row["loops"]:
        for w in pair:
            x,y=0,1
            for a in w:
                x,y=y,x+int(a)*y
            q[w]=y
assert list(q.values())==[3931,3778,4211,3268]
assert min(q.values())**2>2**23
print(q)
PY
```

## Complete marked arms

[Code](core.py) · [output](core.json) ·
[previous computation and proof](../2026-12-28-double-430/mixed.md).
We use the marked entrance graph from that calculation, including
the tests at noncentral positions there. Collect the possible
states after reading each emitted digit, allowing all preceding
silent moves. The silent run bound prevents an extra infinite
silent continuation. An infinite stream with all finite prefixes
accepted is realized by an infinite path by finite branching.
Identify states by their sets of words of length $n$, starting
at $n=0$ and refining until the partition stabilizes. There are
no sinks. Equal triples of next classes (including a distinct
symbol for no transition) are exactly the next equivalence
classes, so stabilization gives language equality.

| $q$ | Entrances | Raw vertices | Subsets | Refinements | Classes | Depth to core | Core vertices | Core digit edges |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| $4.1$ | 202 | 7,135 | 919 | 8 | 145 | 1 | 144 | 199 |
| $4.3$ | 38 | 10,338 | 2,426 | 11 | 436 | 2 | 434 | 675 |

Take successive images of the whole vertex set. They stabilize
at the indicated depths. Distances from and to the first remaining
vertex are finite, at most 24 and 20 respectively, on both cores.
The gcd of $1+r(i)-r(j)$ over edges $i\to j$, with $r$ the forward
distance, equals 1. This is the period since summing around a
cycle gives its length, and the two paths to $j$ can both be
closed along the same return path. Thus we really have primitive
cores. Stopping after the indicated number of digits gives the
finite disjoint entrances used in (3).

## Two thirds

[Code](threshold.py) · [output](threshold.json) ·
[exact residual method](../2026-12-28-rational-variation/bounds.md).
Use the proper-prefix suffix automaton for each list in the output.
Delete sources and sinks to exhaustion, keeping the paths occurring
in bi-infinite words. All retained vertices reach each other, and
the state after sufficiently many 2s has a 2-loop. Each graph has
a branching vertex. The sign checks at $2/3$ use degree 10,
78 trial rounds, integer scale $2^{90}$ and the full interval
$[1/5,4/5]$. Only the final strict polynomial inequalities matter.

| Bans | Vertices | Edges | Dimension |
|---|---:|---:|---|
| `131` | 3 | 8 | $>2/3$ |
| `131,2132,2312,2313,3132` | 10 | 23 | $<2/3$ |
| [Nine words](../2026-12-28-chambers/README.md) | 20 | 46 | $<2/3$ |

## Run log

All four replays above and the continuant calculation completed.
The unchanged previous arms output matched exactly (3.20 CPU
seconds), the core extraction matched (2.05), the polynomial
check matched (0.23), and both example entrances and all four
loop identities passed (0.01). For the first three commands a
file comparison with `cmp` or `diff` gives the same byte test.
The updated checks supplement the earlier proofs. They do not
test the analytical exponents or the spectral estimates numerically.

Before freezing the checks, `python3 -BS work/diagonal/init.py`
used the same subset calculation (32 CPU seconds allowed,
2.05 used). A first complete script took 2.07 seconds under
a 22-second bound. A local sign probe
`python3 -BS work/diagonal/dim.py` on the previously saved
`one1,low1,mid1,cp1` transition rows in `work/hinge`, in order,
gave $+,-,+,+$ at the same degree and rounds in 0.36 CPU seconds
under a 16-second bound. These exploratory inputs are not proof
inputs. A draft combining imports from two different `chart`
modules failed, as did a connectivity check before deleting
transient states. The two final scripts use separate interpreters
and the two-sided trim is explicit. Repeated checks of the final
pressure data agreed. No negative mathematical conclusion is
drawn from the development failures.
