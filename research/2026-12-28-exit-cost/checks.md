# Checks, scope and questions

Source `54606925a9691c0978ba00f60bc0844a90ebbb32`.
Pinned upstream `3d149dc34f94e67fee0bd2a9a51642a9ba8fd537`
unchanged. Local Python 3.12.2 from the root, single process.

```sh
(ulimit -t 12
 time python3 -BS research/2026-12-28-exit-cost/lengths.py)
```

The [small calculation](lengths.py) uses integer cut locations
$(0,1,2,3,4,5)$ and $(0,0,2,3,3,5)$, one site at each cut
after the first, and three further sites at $5,6,7$.
Independently choose each of the eight lengths from $0,1,2,3$.
Of 65,536 cases in each test, the inequality after dropping
the terminal excess would fail in 912 and 224 cases respectively.
Including the excess, none failed and none attained equality
with positive excess. Exit code 0, 1.78 seconds user CPU,
0.01 seconds system. These are finite checks of the bookkeeping.
The [union proof](lengths.md) applies to all real lengths.
The calculation makes no assertion that the trial lengths occur
in any continued fraction.

The result leaves open whether there are rational heights with
$0\le\delta_2<\delta$ in the proposed interval. Even in that
case, is $\delta_2$ alone sufficient on the right of (1)?
The cost of an unavailable exit was bounded without using the
sign of the change of a height under perturbation of the past.
Opposite signs on the same arm might force additional constraints.
The proof does not resolve the existence of an interval about
4.1 or the Berstein conjecture.
