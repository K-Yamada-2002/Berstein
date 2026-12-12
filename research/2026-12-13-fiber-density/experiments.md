# Experiments and checks, 2026-12-13

Base Berstein `91bb6e5644c53fab1068479337064499b740801f`
([#71](https://github.com/K-Yamada-2002/Berstein/pull/71)).
Pinned upstream `3d149dc34f94e67fee0bd2a9a51642a9ba8fd537` is unchanged.
The analytic starting point is the separate
[4.1 draft at b52b463](https://github.com/K-Yamada-2002/Berstein/tree/b52b46361234d844a249608472da77a87c3586a5/research/2026-12-12-density-41).
Its finite inputs are replaced here. The [analytic note](density.md)
gives the argument for the systems in this directory, including
the references to the transfer operator and frequency averaging.

## Decisions during discovery

1. A floating screen used the previous reflection rule, states with
   zero to four recent digits per arm, and 120 matrix iterations per
   trial power. With memory four, the unrestricted ternary estimates
   for $21/5$ lay around 0.495. For $29/7$ and $31/7$ they were
   around 0.513. Thus one should keep track of the dominance
   restrictions before drawing conclusions from denominator alone.
2. The first upward tests on the ternary graph multiplied the
   square-root weights by 1.003. At denominator five neither 140
   iterations nor a longer trial of 4,000 gave the desired certificate.
   Comparing successive iterates with averaging was inconclusive.
   The test against the initial constant vector, using 1.0014
   instead, succeeded there at 1,200 iterations with memory three.
   The separate Python test now uses the power $499/1000$ directly.
3. To include all classical words, we allowed a central 4 above 4.4
   and imposed the simple neighbor exclusions for other 4s.
   The new interval for each tail is $[1/5,5/6]$, and 1.0017 suffices
   for the power comparison. The pilot with memory one at denominators
   31 and 37 hit the 3,500-step cap there. Memory two resolved both.
   The final pooled test completed on all 98 denominators other than
   seven in the range 2 through 100.
4. At $21/5$ the four necessary bans permit the sharper test at
   $57/125$. At $29/7$ they suffice for the original bound. The
   upper tests with a step cap gave no lower bounds.
5. For $31/7$ the graph starting at `12 / 12` with bans
   `1313,3131,21312` suggested a dimension near 0.503. We ranked
   vertices by the product of forward and backward weights after
   100 floating iterations at exponent $1/2$. The vertex recorded
   in [pressure.py](pressure.py) was then tested directly with
   integer lower bounds. For both loop tests we stop at the first
   multiple of ten with weight above eight, up to 6,000 steps.
   Both completed. Matrix powers avoid listing the exponentially
   many return words. The free-tail code uses only the earlier
   five bans, so the 1,278 matched rows need no extra search.

## Reproduction and status

The [aggregate replay](verify.py) completed. Individual commands
from the repository root are

```sh
here=research/2026-12-13-fiber-density
pairs=research/2026-12-13-rational-returns
work=$(mktemp -d)
python3 -B "$pairs/verify.py" | diff -u "$pairs/verification.json" -
node "$pairs/audit.mjs"
c++ -std=c++17 -O3 "$here/upper.cpp" -o "$work/upper"
"$work/upper" | diff -u "$here/upper.txt" -
python3 -B "$here/pressure.py" | diff -u "$here/pressure.json" -
python3 -B "$here/verify.py"
```

Repeating the upper test with `-O2 -fsanitize=undefined -fno-sanitize-recover=all`
in place of `-O3` also gave the identical table.

The five columns in [upper.txt](upper.txt) give the denominator,
count of rational heights, memory, reachable states and power used.
The [Python output](pressure.json) includes the exact rational
bounds at the stopping powers. All finite conclusions are independent
of the floating screens. The smoothing, slicing and annulus steps
are mathematical arguments for review. There is no numerical claim
about the onset of the density estimates.

**Open questions.** Does the difference of the exact fiber at $31/7$
contain an interval about zero? The height is already within the
recorded spectral interval. This asks which witnesses suffice.
At $21/5$ recombination alone is too thin. Can an interval be
verified after the two arms switch to independent tails? The
[double-grid test](../2026-12-13-double-grid/README.md) places a
further restriction on one candidate proof.
