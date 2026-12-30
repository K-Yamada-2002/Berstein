# Computation log

30 December 2026 UTC. Search at
`e9949a3826ef173c0f57595ca6fa55fd0b07c953` with the local
duality files, exact scripts on
`7e71e208e583f62939ff9da9588a8bcbe26754d9`. Upstream
`3d149dc34f94e67fee0bd2a9a51642a9ba8fd537` unchanged.
Local files in `work/duality` and `work/dual-chambers`.
Times in CPU seconds with limits after the slash. Standard library
Python 3.12. The separate driven-table replay is independent.

## Data

[Graphs and loops](../2026-12-30-duality/graph.json).
Use [the preceding builder](../2026-12-30-duality/images.py)
for the two regular symmetric graphs cp35 and nine, accessing
[the 41 restrictions](../2026-12-20-width/maxima.json)
and [the nine restrictions](../2026-12-29-returns/reversals.json).
The name cp35 is retained. Neither a graph search nor a change
of restrictions enters the radius checks.

## Exploratory choices, no numerical inference

* First gaps along rays $(a,1,b)$ normalized to unit norm,
  using the first-denominator cut in cp35. Initial cuts
  6, 11, 19, 39 and directions $(0,.5),(0,-1),(.52,-.27),
  (0,0),(1,0),(.2,.6),(.4,.2)$ (.63+.04/5). Next use
  cuts 4, 6, 8 and $10a=-12,\ldots,14$, $10b=-24,\ldots,16$
  requiring $1+2ax-bx^2\ge.25$ at $.29,.78$ (.80+.01/6).
  Candidate $.15465229$ near $(.3,-.5)$. Then cut 6 with
  $100a=15,\ldots,64$ and $100b=-63,\ldots,-13$, plus
  $(.3,-.5)$ at 6, 12, 19, 30 (.87+.01/5).
  Candidate $.1498386$ at $(.37,-.38)$.
* Starting around $(.0465556,.125826,-.047814)$, take the
  nearest fourteen faces, test projections onto intersections
  of triples and compare at 6, 12, 38 (.41+.02/6).
  Candidate norm $.1494990534672678$. The final digits change
  in the exact calculation. The same three faces work for nine.
* Pilot using inner endpoints on the $2^{-19}$ grid and
  $2^{-21}$ units for the coefficient square, with radius
  $314573/2^{21}$. Generate the input, build the local C++
  test and run the square subdivision (.13+.03/5, .52+.52/11,
  .03+.00/14). It visited 5,149 nodes in cp35. Replaced by
  arbitrary-precision integers in [the actual test](sphere.py).
* Near each endpoint pair, with the derivatives frozen, retain
  distances through $2h$, stop at diameter $h/500$, and scan
  $h=10^{-4},\ldots,10^{-9}$ for uncovered distances (.18+.04/8).
  Repeated at $h/400$ for both graphs (.27+.02/6). The true
  derivatives and infinitely many powers of the periods are
  handled in [the proof](inward.md). The six greedy paths belong
  to the 111323 cycle. Other endpoints may also reach a 1333
  cycle. A trial using the trace-102 formula at a different
  endpoint stopped at its trace assertion. For the separating
  points in the proof we use interval bounds from the graph.

## Checks

The [replay commands](README.md#再現) for the three JSON records
matched the saved outputs byte for byte (.33+.01, 2.44+.01,
.43+.00, cap 14 each). The square traversal without the additional
interval in (2), `sphere.check(name, False)`, stops at its minimum
half side in both models (1.36+.02/9 for both expected assertion
failures, center ticks 1546321, −1630209). This control alone would
leave coverage undecided.

The rational check rounds the three coordinates of the final
witness down at $10^{-15}$. It uses only the graph and a recursion
with the full residual interval $[1/4,4/5]$. Each unresolved
rectangle replaces the longer interval by **all** children, ties
to the second. The numerator of $D$ clears by more than
$10^{-12}$ after normalization throughout each leaf, including
outer errors from using the full residual interval. The command
(.04+.02/6) gives, in order, node count, largest total depth and
the minimum margin rounded down in units of $10^{-15}$.

```text
cp35 254 24 308796
nine 253 24 308796
```

The distance of the actual contact boundary from the identity,
including whether this is positive, remains open for both graphs.
