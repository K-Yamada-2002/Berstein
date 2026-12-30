# Sources, scope and finite checks

30 December 2026 UTC. Work on `codex/berstein-20261228` from
`9024504e875159aef346180f4cf2f2dbc8b321c5`. Pinned read-only
`upstream` at `3d149dc34f94e67fee0bd2a9a51642a9ba8fd537`.
The projective and pressure arguments are analytic proofs
submitted for review. They have no Lean verification.

## Inputs

* The infinite-orbit step uses
  [Benoist and Quint, *Mesures stationnaires et fermés invariants des espaces homogènes*, Ann. of Math. 174 (2011), Corollary 1.2(b), p. 1112](https://annals.math.princeton.edu/wp-content/uploads/annals-v174-n2-p08-p.pdf#page=2).
  The hypotheses and the semigroup are checked in [lattice.md](lattice.md#reaching-the-open-set).
  The quantitative rate uses a separate argument, with no assumed
  effective orbit theorem.
* The estimates on the language with separate minimizing exteriors
  use [the previous word proof](../2026-12-28-absolutely/words.md).
  [weights.md](weights.md) records the small extension needed below 4.
* The lower estimate for the Assouad spectrum additionally uses
  [localization](../2026-12-30-local-tests/slices.md),
  [derivative selection](../2026-12-29-zooms/stops.md) and
  [the copy argument](../2026-12-29-zooms/copies.md). It is not
  used for the estimates at individual parameters, the increment
  bounds, or the results for transfer languages.
* The cp35 and nine suffix graphs are imported from the
  [overhang work](../2026-12-30-overhang/models.py), with the
  same input lists in
  [maxima.json](../2026-12-20-width/maxima.json) and
  [reversals.json](../2026-12-29-returns/reversals.json).

## Checks from the repository root

```sh
set -eo pipefail
d=research/2026-12-30-lattices
(ulimit -t 4; python3 -BS "$d/checks.py") | cmp - "$d/checks.txt"
```

[Exact checks](checks.py) and [expected output](checks.txt).
All runs below were local with one process. CPU figures are user
and system seconds followed by the CPU ceiling.

1. The finite-orbit test runs through the unimodular pairs modulo
   $m$ up to unit scaling for $2\le m\le100$. These lines describe
   $M\mathbb Z^2$ modulo $m$ for primitive integral matrices of
   absolute determinant $m$, by the two Smith factors $1,m$.
   The test enumerates binary $W$ of even length from 0 through
   18, stopping on coverage. The column $B_{2W1}e_2$ reaches all
   7,663 lines by length 12 of $W$. This makes $(0,1/\sqrt m)^t$
   available in the transported lattice. For $4+p/q$ it also
   rechecks the corresponding column by a second recursion and
   the congruences for $m=q^2$. In particular for $41/10$ the
   word `2221121211` gives $(277,670)^t$, with $277\equiv67$
   modulo 10. Together with the next digits `21` this excludes
   a particular prefix in the exact equation with digits at most
   four. It does not exclude $41/10$.
2. The vertical inequality is checked with a rational slack for
   $4\le A\le100$. For the integer-height construction all
   1,364 words of lengths 1 through 5 on four digits are checked
   for the order of the four binary continuations and the exact
   excess formula. These two checks and the finite-orbit test
   ran in .23+.01/12. The all-parameter proofs are independent
   of these finite checks.
3. For the graph applications a preliminary reachability check
   on cp35, nine and low gave 128, 20, 10 vertices reachable
   from the all-2 state, all returning there (.02+.01/4).
   The recorded checker tests cp35 and nine, including binary
   continuations and the fixed state after the memory-length
   run of 2s. The full check completed in .24+.02/4.
   The suffix graph construction and these finite facts enter
   the application to the two specific models.

The estimates give no explicit positive numerical dimension loss
in (16), evaluation of the best $\theta_\pm$, or positive lower
bound for the projective radius in (H). The next question in
the transfer problem is to retain a nonempty contact even for
transformations with displacement much larger than the final
observation scale. The interval registry and image are unchanged.
