# Inputs, diagnostics and completion record

30 December 2026 UTC. The first cycle and synchronization
searches were made at
`7e71e208e583f62939ff9da9588a8bcbe26754d9` with local
`research/2026-12-30-chambers`. The depth-7 export,
certificates and four-word tests use base
`ecb927013ef4b31a147e97a0b0539709ad01da27` including that directory.
Pinned upstream
`3d149dc34f94e67fee0bd2a9a51642a9ba8fd537` unchanged.
Python 3.12 with standard library. CPU times below are user
and system seconds followed by the limit after the slash.
All runs here are separate from the driven-table tests.
These use the [same graphs](../2026-12-30-chambers/experiments.md#data)
and [prefix matrices](../2026-12-30-chambers/field.py).
For an independent check of the graph properties see
[the earlier certificate](../2026-12-30-duality/graph.json).

## Choice of words and paths

These exploratory steps explain the origin of the finite inputs.
Only the exact replay below is required. Scratch files are in
`work/dual-chambers`, then `work/unique`. Commands for the
scratch searches use `python3 -BS` with `PYTHONPATH` including
the chambers, duality, and local search directories.

* Greedy returns for both endpoint orientations have counts
  183 and 73 for the two cycles in cp35, 26 and 14 for nine.
  `fan.py` used linearization at the maximum for `231113`
  and `1333`, and relative resolution $2\cdot10^{-5}$,
  rescaled by the return for the first layer. Examine radial
  gaps with endpoint ratio above 1.07 (.50+.02/6). For gaps
  $(a,b),(c,d)$ in the two axes the sum misses
  $(a+\lambda c,\min(b,\lambda d))$ if nonempty.
  Test the first 11 with resolution $.001$ and lower endpoint
  factors 1.02,1.04,1.08,1.13,1.15,1.25 (.10+.01/6).
  For mixed cycles take up to 9 per side of ratio above 1.3,
  factors 1.02,1.04,1.05,1.1, shifting $y$ by up to 3 periods
  in either direction and $x$ by 0 to 3 (.10+.01/6).
  `children.py` to depth 7, ratio 1.6 and upper endpoint
  above $.0002$ (.15+.02/4). Small subcollection with factor
  1.025, first 7 and 5, offsets up to one (.10+.01/4).
  Sufficient gaps of this form left uncovered ratios.
* `solo.py` examined pairs of isolated sum endpoints on cp35
  with denominator cutoff 15 (95 intervals), at
  $\lambda=.243,.25,.2583,.265,.275$ (.11+.01/6).
  `traverse.py` chose the pair with separation persisting
  furthest to the right, advanced by .995 of that length
  and used cutoffs 5,8,12,16,23,32, stopping on coverage
  or lack of progress. Cap of 60 selection steps.
  Endpoint upper limit $\min(1.05,4.38\lambda)$ or
  $\min(1.05,2.29\lambda)$ (.74+.03/10).
  The final search with cutoff 32 for A and 5 for B gave the
  inputs of [entry.py](entry.py). The first exact version
  stopped at .9998 (.47+.02/10). Separating the exchange
  equality symbolically now handles the half-open interval
  up to 1 (.52+.01/6).
* `sync.py` tried equal words from B with shape in
  $[.30,.31]$, $m=.999$, depths 5 through 7, node budget
  120 and resolution $10^{-8}$ (.39+.02/7). Examples
  `3`, `133`, `1231233`. Depth 9 with budget 150 and
  resolution $10^{-9}$ took .74+.01/8. `graphSync.py`
  searched from a past ending in `333` or `33`. Stop on
  the first word separated in each branch, allowing any
  terminal state. Use reversed past on $[1/4,4/5]$,
  $m=.999$, 110 recursive splits and $10^{-10}$ width cutoff.
  (Maximum length, past length) equal to (2,2), (3,3),
  (4,3), (5,3) took 1.21+.02/8. Repeat for maximum 5,
  .85+.01/6. A batch at 6,7,8 with CPU limit 9 finished
  both at 6 and cp35 at 7, then timed out. The nine graph
  at 7 took 2.48+.02/8. No depth 8 result. Export at
  `grab(name,7,3)` took 7.32+.04/15 for both graphs.
  [The routes](routes.txt) are the only search output
  used in [diagonal.py](diagonal.py).
* First exact pressure check at .25 (.12+.02/6), trial
  exponents .251 to .257 in steps of .001 (.15+.01/4),
  final choices .256 and .255 (.15+.01/5). The bound on
  dimension is one-sided. No optimization claim is made.

## A displacement and a short example of the criterion

* `face.py` varied the three contact equations in
  [the 28-cylinder model](../2026-12-30-chambers/radius.md)
  in units of $10^{-6}$, including (65,0,47).
  `gaps.py` first lacked the duality path. With that included,
  inspect the two axes near each contact up to .0024,
  with resolution $3\cdot10^{-7}$ and sum limit .002, using
  frozen first derivatives (.64+.03/7).
  `target.py` started at (513,109,152), (250,109,47) and
  (513,109,47). Use five updates toward the midpoint of
  the widest missing interval within 14 units, with
  resolution $6\cdot10^{-7}$ (.43+.02/7). Rounding the
  coordinates from (513.2,109.1,152) gave
  $$
      10^{12}z=(57167026842,120140811393,-27825822099).
  $$
  For this rational point and both graphs [lock.py](lock.py)
  checks the **actual** bilinear equation, not its linearization.
* `power.py` looked for nearby powers of the two cycles with
  $3\le m\le79999$, nearest $n$, keeping $n\ge2$, in the logarithmic
  scale matching, and up to two further B returns, with
  tolerances $12\cdot10^{-6}$ and $1.7\cdot10^{-6}$
  (.19+.01/4). First candidate at $m=42406,n=36399$.
  `fourpilot.py` tried opposite words with cutoffs
  5,15,40 and denominator limit $28N$ (.09+.02/5).
  Candidate `2211233`, `22111233`. The second long prefix
  was not admissible in nine. No certification of the long
  candidate is used here.
* `short.py` explored shorter subgaps, initial ratio cutoff
  1.3, with 7 and 5 leading choices, repeats 0 to 3,
  initial words `311121331333` and `231112123121213212113`.
  Target 1.069349. No hit in 12,000 pairs of total length
  at most 136 at tolerance $16\cdot10^{-6}$ (1.40+.04/7).
  At 12,500, length limit 154, tolerance .009, a candidate
  near 1.06728 (1.46+.02/9). These filters give no universal
  statement about four words.
* `tiny.py` took the 20 branches to a first B entry with
  parent denominator below 28, in cp35, for each of the four
  words. Filter for $x\le y$, opposite parity of the first
  two, derivative square-root ratio between $1-2R$ and
  $1+2R$, and improving norm below $R$, initially $.47$.
  Use at most 210 floating-point product rectangles per test.
  10,378 tests and one candidate (1.91+.11/6).
  The [exact check](lock.py) uses that candidate on both
  graphs (.13+.03/6).

## Exact replay

```sh
set -eo pipefail
d=research/2026-12-30-unique
for f in entry diagonal lock
do
  (ulimit -t 9; /usr/bin/time -p python3 -BS "$d/$f.py") | cmp - "$d/$f.json"
done
(ulimit -t 6; /usr/bin/time -p python3 -BS "$d/checks.py")
```

The three files were reproduced byte for byte (.49+.01,
.16+.01 and .12+.00/9). [checks.py](checks.py) independently
propagates 102 greedy digits at all 316 cylinder endpoints per
graph and uses the reversed period for the shape. Using the
saved weights, it verifies the lower factors with a continuant
recurrence and integer comparisons at $10^{-15}$.
A floating estimate only initializes the search for each
integer. Negative controls reject an excessive range of
ratios for the mixed corner, a single contracting loop with
insufficient weight, and a claim about the wrong pair of
exceptional cylinders (.48+.03/6).

All proof certificates terminate. The mixed powers used in the
selection proof are existential, via an irrational rotation.
The proof applies to both graphs separately. The next open
issue is [a uniform second contact](four.md), or a sequence
of exceptions tending to the identity.

Final repeat on the same base, four successful runs,
.49+.01/9, .15+.00/9, .11+.00/9 and .41+.00/6.
The two lists of endpoint comparisons each contain 118,124
alternative products, counting the ratios separately.
