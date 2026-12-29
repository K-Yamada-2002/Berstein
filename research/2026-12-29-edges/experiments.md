# Edge restriction calculations

2026-12-29 UTC. Base `91e04a2ba12b5683dc497c1e76b125e8b25fc1ba`,
upstream `3d149dc34f94e67fee0bd2a9a51642a9ba8fd537` unchanged.
Local zsh. Times are user + system / per-process CPU limit in seconds.
The final verification is standard-library Python. Work-directory
discovery runs are described to distinguish their scope, including
the stops. Floating work used NumPy 2.5.1 and all three thread counts
`OPENBLAS_NUM_THREADS, VECLIB_MAXIMUM_THREADS, OMP_NUM_THREADS` set
to 1. No floating results enter the certificates.

## Preliminary enumeration

* Load `shortest.ADJ` and `reader.MASKS`, determine binary
  reachability from 16, .57+.05/5. The binary set uses 20 edges,
  two of them active. Keep them, trim each trial to the component
  of 16 and branch by edges of a greedy high path at 4.1. The
  first run hit its 10,000-node stop 5.40+.04/14.
* Precompute high paths up to length 8 by extending the wider side,
  branch by first absent edge in a short condition and use longer
  greedy witnesses if needed. 4.1 complete at 3,394 nodes with
  16 candidates, 4.2 hit 15,000 nodes, 4.3 not started
  (6.28+.06/13 total). No maximality claim for the latter two.
* The earlier marked evaluator asserted its 4.2 lower bound
  (.56+.03/5). Switched to `reader.best` on each pure direction
  and `reader.bounds`. Inspected the 16 maxima and the presence of
  X and cp35 exclusions (.63+.05/5). Removed a `check` module name
  collision in the exploratory dimension calculation (.09+.03/8)
  by loading the pinned chart generator under a unique name.
  Numerical degree-20 transfer iteration using `fit.iterate`,
  starting exponents .62 and .66, up to 8 secant steps,
  .69+.04/8. Minimal exclusions .61+.05/6. The earlier low
  background of [edge_gaps.py](../2026-12-20-width/edge_gaps.py)
  has the same maximum as graph $A$, but uses a different list.
* The edge search without protected edges, still keeping the
  component of 16, produced 214 and 530 initial conditions at
  lengths 8 and 11. The latter run hit 22,000 nodes (8.91+.15/10).
  The proof uses length 10 and includes components missing 16.

## How the candidate list was selected

Use all strongly connected components after each removal. Propose
upper dimension tests on a 12-subinterval grid for $s=7/11$ with
up to 18 iterations, and high path tests from length 8. Initial
floating attempt at 4.1 reached 611 nodes including 283 provisional
dimension eliminations (.76+.05/10). The endpoint interpolation
index was clamped in the rational version, which also replaces the
floating inequalities by exact power comparisons. The root
tests below are performed anew from all edges.

* Run at 4.105, 4.11, 4.12, 4.13, 4.14, 4.16 and 4.18
  (2.36+.03/12). One maximal candidate through 4.13, then 4, 5
  and 8 respectively. Compare degree-20 estimates and 40 digits
  of both maximizing tails at 4.14 (.57+.04/8). Repeat the search
  at 4.13299318328 and 4.133 (1.00+.03/12) and inspect the surviving
  maximum in the first case (.54+.02/8). Degree-30 estimates for
  the three trial winners, .57+.05/8, and their minimal words,
  .48+.01/6.
* First rational pilot stopped at the rightmost grid coordinate
  (.51+.03/16). Allow the right endpoint of the last subinterval.
  Tested all 283 provisional eliminations by strict inequalities.
  Degree 30 failed at the third polynomial lower bound
  (2.79+.08/16 total). Degree 34, 85 steps, and centering the
  third proposal at .63653003211141 passed (3.52+.06/16).
* An initial verifier at cutoff 4.133 stopped on an exchanged
  pair, 1.86+.04/17. Inspect ties and removal of one edge of
  `3122` (.56+.03/5), allow exact agreement in either order and
  repeat successfully (4.84+.07/17). The finite cut depths 9 to
  13 for binary 4.1 took 1.09+.02/9, from 10 on requiring no
  additional witnesses. Inspect all single-edge drops in $A,B,C$
  with grids 12 and 32 (.65+.02/10). The recursive descent from
  those three with grids 12 and 48 retained 27 graphs
  (1.19+.02/10). With degree-14 lower tests at the minima,
  3.26+.02/18.
* Extend descent to the four candidates at 4.14. Heights of the
  59 provisional survivors and their six groups (2.22+.04/10),
  then all 33 minimal lower tests with degree 14, 35 iterations
  (6.47+.03/18). Initial clause lengths 8, 9, 10 at 4.14
  (3.99+.03/13) required 5, 3, 0 later witnesses respectively.
  Retain the last depth and remove all dynamic witness code.

## Final proof runs

The first full 4.14 run took 10.96+.04/25. The separate pressure
lower grids and two-direction interval test took 1.73+.02/17.
After adding assertions on the bans, checking the `22` reset
globally, and using explicit division by the scale in the upper
grid, the full report agreed byte for byte. Times
11.34+.07/23 and 1.76+.02/9. Then retained the minimal bans for
all 59 graphs, previously computed only as intermediate data,
10.55+.04/23. Removing just that field gives the previous record
exactly. All 59 lists distinct, longest word length six
(.01+.01/5). Final secondary check 1.83+.03/9. From the repository root,

```sh
d=research/2026-12-29-edges
set -eo pipefail
(ulimit -t 23; time python3 -BS "$d/verify.py") | cmp - "$d/report.json"
(ulimit -t 9; time python3 -BS "$d/cross.py")
shasum -a256 "$d/report.json"
```

SHA-256 `2a55d328e3048b912167f133beff41be2d29a88a837d025cbfd5a5743298cc89`.
Next question. How much more can extra memory buy near 4.1, and
can a small enough language still have a stable interval for the
sum of continued fraction sets? The dimension comparisons answer
neither the latter question nor the conjecture.
