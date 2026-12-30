# Input and run notes

2026-12-30 UTC. Base `60290e0157ae8edfbf66b02201cca361d3ad7eb8`,
upstream `3d149dc34f94e67fee0bd2a9a51642a9ba8fd537` unchanged.
Use [the cp35 list](../2026-12-20-width/maxima.json) and
[the nine list](../2026-12-29-returns/reversals.json) at this base.
Graph and hull replay uses [the diagonal graph](../2026-12-29-diagonal/threshold.py),
[the endpoint bounds](../2026-12-30-duality/images.py) and
[the stopping routine](../2026-12-30-chambers/corner.py). The separate
[bridge check](bridge.py) reads the lists via [models.py](../2026-12-30-overhang/models.py).

From the repository root, Python 3.12.2, assertions enabled.

```sh
set -eo pipefail
d=research/2026-12-30-either
for s in bridge paired one miss
do
  (ulimit -t 12; python3 -BS "$d/$s.py") | cmp - "$d/$s.json"
done
```

* `bridge` .01+.01/3. Preliminary terminal-run and split counts
  also tried the smaller five-ban list in `models.py`, and split
  lengths 0 through 3. Only the two graphs and runs 1,2 in the
  saved result enter the proof.
* `paired` initial inward cover 1.98+.04/14, then 2.10+.04/12
  with outward separation and the 150 test.
* `one` scratch interval evaluation stopped at a 650-node
  diagnostic guard (8.98+.10/15). Restricting the children
  to remaining intervals gave 1.48+.03/12. With vertex signs
  1.56+.02/9. The final version checks the additional positive
  `.09` band on the second row, and the spelling of the four
  extremal strings (1.69+.03/9). Only the final version is used.
* `miss` .23+.02/5. Integer bounds also enclose the coefficient of
  $xy$, which is in $\mathbb Q(\sqrt2)$ in this example.
* Times are user + system seconds / cap. The `one` record stores
  $t_*,s_*$ in $10^{-14}$ ticks and the radius in $10^{-10}$ ticks.
  Its slack and the `miss` margin are in $10^{-14}$ ticks. The
  `paired` endpoints are at scale $10^{14}$ before allowing three
  ticks of rounding, $t$ tiles and $v$ bound at $10^7$ (the latter
  is the bound on $k^2|v|$). Intervals are closed.

## Pilot choices

Exploratory floating-point calculations used local scratch scripts
and only supplied parameter choices. The following details allow
repeating the searches without depending on the scratch files.
For each threshold $q$, transform the two endpoints returned by
`bounds` for every `stop` by $Z$. For given $t,w$, form the ranges
of $y-x-(x+y)t-xy w$ over all products of these hulls. Sort and
merge including closed endpoints.

* At $t=w=0$, test both graphs for
  $q=2,3,4,5,6,7,8,10,12,14,16,20,26,32,42$ and then
  $4,6,16,26,42,60,80$ with the final active pairs recorded
  (.21+.02/5, .62+.04/5). Two endpoints near $.12567054$ and
  $.12557038$ suggested the exact pairs in [the proof](radius.md).
  For cp35, $t$ in thousandths at
  $-22,-17,-11,-8,-6,-5,-4,-3,-2,-1,0,1,2,3,4,5,6,8,11,17,22$
  with $w=\pm.00373$ took .46+.01/7 at 26, and .10+.02 and
  .10+.02 at 6 and 16 (group cap 3). A much earlier gap appeared
  near $-.008$ at 16 and 26.
* At $t=0,\ u=-v$ compare the distinguished endpoints to all
  other products for $k=0,.1716$ at 6 and 26 (.32+.01/4).
  Refine only the 26 product, at $k=0$, and find gaps within
  $.00005$ of the upper end. Thresholds 70,150,240,550,1000,
  both languages, .95+.02/7. At 150 the omitted band appears
  with the two left prefixes `3111322` and `3111323` opposite
  `11132113`.
* On $u=v,\ k=\alpha$, use the extrema of
  $(y-x-(x+y)t)/(1+k^2xy)$. NumPy 2.5.1, one thread, cp35,
  $[-.018,.018]$ in 1801 and 361 evenly spaced values at
  $q=26,38$ respectively (1.73+.04/12, 1.09+.04/12).
  Both show the limiting two products. Check their crossing
  and the next-nearest products also in nine. Refining them
  separately at $q=60,95,180,335,640$ in cp35 took .39+.02/5.
  In units of $10^{-6}$ the first gaps at 60 start above
  19 and 8. Moving the two signed clearances to pairs of
  values including $(5.205,2.536)$ and $(20,11)$ and checking
  the other 26 products (.20+.03/4) suggested using the
  nearer crossings.
* Target the strip $-.007748\le t\le0,\ .07625\le u\le.07661$.
  Retain only products meeting the strip, and bisect $t$,
  subtracting ranges common to the tile. The initial search
  timed out (9.94+.06/10). With midpoint sampling, stopping
  below `1e-8` width in $t$ or within `2e-8` in norm of the
  current best, a second timed run (9.97+.04/10) returned
  trials through $q=55,80,120,170,240$ but did not finish 320.
  The trial at 120 gave $t=-.0069396358947753905$,
  $u=.07656244997630725$ (.11+.01/4 to inspect nearby products).
  Use the same search in offsets $[16,55]$, $[-3.3,-.9]$
  in millionths from this point at 380,540,780,1100 in cp35
  (.52+.01/6). The chosen 780 displacement was then rounded
  and examined on both graphs (.21+.01/4). The final exact sweep
  covers all products, independently of this targeting.

No negative conclusion follows from the two time limits.
The main open question is a positive lower bound independent
of the stopping threshold at one fixed exponent. These results
do not change the interval registry, the figure or the proof
of the simultaneous extension at the high end.

Replay of all four final scripts with byte comparison completed
in 4.00+.06 CPU seconds (15 per process). Local Markdown links and
anchors checked. These are deterministic replays of the same
programs, not independent implementations.
