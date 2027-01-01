# Exact stem compression for the five-branch 4.1001 fiber

1 January 2027. This addendum replaces only the initial-stem pair
of the companion five-loop (\dim_H K>1/34) construction.
The same five paired returns, same ordinary language, same weights,
and same exact residual up to common sign are preserved.
The final literal left and right stems have lengths **153 and145**
(total 298), rather than 7518 and 7490. Both independent mathematical
audits recheck the guard, all 60 seams and 12 padding cuts,
all five exact returns and all pressure inequalities. This changes
the physical scale of the construction substantially, but still
does not certify any nondegenerate interval.

## Exact path shortcut discovery

Read the previous known stem path using the deterministic
residual-first derivative policy; record every residual and literal
suffix-state pair in order. For each index i, try **alternate**
outgoing digit choices, and explore a bounded local forward graph.
If a state equals a later state j of the known path, the new path
segment of length d may replace the original segment from i to j
whenever d<j−i. It may change many nonnested finite past digits,
but the residual is exactly identical up to global sign and the
same ordinary language states are reached. No numeric approximation
or change to the represented exact height is involved.

The set of accepted shortcuts forms a DAG on the original ordered
path indices. A forward shortest-path dynamic program combines
compatible disjoint shortcuts. Repeat this procedure on the newly
shortened path, increasing the local search limit.
The observed passes (number of actual path digits includes the
initial two binary digits on each side):

| maximum local depth | cap per local search | before → after | separately observed candidate improvements |
|---:|---:|---:|---:|
| 32 | 1024 | 15008 → 3934 | 59 |
| 64 | 4096 | 3934 → 1634 | 3 |
| 128 | 12000 | 1634 → 412 | 5 |
| 256 | 50000 | 412 → 298 | 2 |
| 512 | 100000 | 298 → 298 | 0 |

The candidate improvement counts are successful DP relaxations,
not necessarily the number of shortcuts actually used. No claim
of globally shortest stems is made.

Independent exact proof replay:

    python3 -BS audit_best.py multi-tiny.json | diff -u audit-tiny.json -
    python3 -BS audit_best_matrix.py multi-tiny.json | diff -u audit-tiny-matrix.json -

Optional reproduction: prepare `current-prefix.txt` as the two
literal stems in the companion `multi-best.json` (one per line),
compile `shortcut.cpp` with g++ -O3 -std=c++20, and for each
depth/cap pair above run

    ./shortcut 41001 10000 DEPTH CAP
    cp local-short-prefix.txt current-prefix.txt

The result is the two stems in `multi-tiny.json`. The shortcut
search is only a discovery tool; the exact theorem checks depend
on the final literal words and their independently audited matrix
identity, not on correctness of the search code.
