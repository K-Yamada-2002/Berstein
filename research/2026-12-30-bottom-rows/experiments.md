# Inputs and small checks

30 December 2026 UTC, base `8547715832458a83357360a22ba183e837e9d359`,
branch `codex/berstein-20261228`. The read-only submodule is at
`3d149dc34f94e67fee0bd2a9a51642a9ba8fd537`. The asymptotic
arguments are proofs proposed for review. They are not Lean
formalizations and do not add any interval to the registry.

## What the proofs depend on

* [The arithmetic estimates](arithmetic.md) use
  [the lattice calculation](../2026-12-30-lattices/contacts.md)
  and thus its [orbit theorem input](../2026-12-30-lattices/experiments.md).
  The count of [exceptional heights](exceptional.md) uses
  continued fractions and the elementary word bound.
* [The attainment criterion](criterion.md) uses the
  [11-rule application](../2026-12-29-reserved/applications.md).
  The [uniform sharp example](sharp.md) only needs the smaller
  [three-word table](../2026-12-28-projective/cover.md).
* The convergence of the [stationary windows](stationary.md)
  is separate. It uses the [local limit](../2026-12-30-local-tests/windows.md),
  [diagonal and gap estimates](../2026-12-29-zooms/copies.md)
  and [branch counts](../2026-12-28-slices/checks.md).
  The external renewal input is
  [Algom, Rodriguez Hertz and Wang, Claim 2.1](https://arxiv.org/pdf/2306.01275v2#page=6)
  and [Theorem 3.1 and proof of Proposition 3.2](https://arxiv.org/pdf/2306.01275v2#page=33),
  as explained in [the norm and nonconjugacy check](../2026-12-28-slices/renewal.md#renewal-input).
  No quantitative lattice orbit assumption enters this part.

## Reproduce from the repository root

```sh
set -eo pipefail
d=research/2026-12-30-bottom-rows
(ulimit -t 9; python3 -BS "$d/stationary.py" 3 4 5 6 7 8) | cmp - "$d/stationary.txt"
(ulimit -t 4; python3 -BS "$d/check.py") | cmp - "$d/check.txt"
```

[Stationary values](stationary.py) and [output](stationary.txt).
For $N=2^n,\ \delta=1/n$ the script enumerates all four-digit
alphabet words with $N\le d\le2N$. For ordered arms with $u=e-c>0$,
$v=d-f$ runs through the positive integers up to $d-N$ and
$3(2N-c)/7$, since $7v/3\le u\le5v/2$. Group the other words
by denominator and parity and use the integer bounds on $u$.
The other sign just exchanges the arms. Each site uses two
independent maxima at real endpoints. The number of passing
pairs counts one per unordered pair, before clipping to $J$.
The reported gaps are components of $J$ minus the **finite**
union. They carry no spectral exclusion. Sum lengths by
rounding each downward in units of $10^{-15}$ and allowing
one such unit per component. The digest uses lines of reduced
center, one space and multiplicity, in increasing order.

|$N$|words|tested pairs|passing pairs|distinct centers|length missed in $J$ to six decimals|
|---:|---:|---:|---:|---:|---:|
|8|64|6|0|0|.420000|
|16|201|70|4|4|.412188|
|32|551|641|24|24|.411016|
|64|1,635|4,835|138|138|.409836|
|128|4,891|37,976|811|811|.406819|
|256|14,525|316,493|5,327|5,325|.401451|

These values are small-scale checks of a definition. The
thresholds and constants in (19) have not been made effective.
They cannot be used at these scales to assert spectral membership.

[Cross-check](check.py) and [output](check.txt).
For $N=32$ independently generate both reversed expansions of
each reduced fraction with denominator $N$ to $2N$, then loop
over all word pairs. Evaluate at the rational stationary tail
directly and check all four endpoint choices at every potentially
high site. The entire multiset of surviving centers agrees.
Check (22) and the determinant identity (3) on the 641 pairs,
the sharp family for indices 0 through 99 and both perturbations,
and the label, band, cut and first competitor bound used from
the three-word cover. The competitor code here is that of the
original check. This does not replay that table or the 11-rule
calculation.

The two preliminary parts of the enumeration, $n=3,\ldots,6$
and $n=7,8$, took .05+.01 of 6 and 1.53+.00 of 12 CPU seconds.
The small check took .13+.02 of 6. The displayed joint replay
and cross-check took 1.58+.03 of 9 and .13+.00 of 4 and matched
byte for byte. These were bounded single-process local runs.

## Exploratory calculations

These probes preceded the closed formula in [the sharp example](sharp.md).
All were under `work/bottom-rows`. None of their negative results
is used in the proof. Times are local CPU seconds (user plus
system) with shell limits. The auxiliary names are recorded
for distinguishing them from the two maintained scripts.

* A skew difference of the two middle matrices by one or
  two times the elementary alternating matrix was tried on
  ternary words of length at most 10, then via factor pairs
  of $x(x+1)-1$ for $2\le x<2000$. No usable example in those
  trials, .14+.01 of 6 and .10+.00 of 5.
* `const.py` matched leading coefficients of the two bottom
  rows for $P i^n C i^n$ and $Q i^n D i^n$ with $i=1,2$,
  binary words of lengths at most 7 for $P,Q$ and 8 for $C,D$.
  The match uses $(c_P\rho+d_P)(\rho,1)B_C(\rho,1)^t$ for
  $\rho=[0;\overline i]$, the other side analogously,
  opposite parities, a floating lower cutoff $.641$ on each
  limiting arm and $1.3773$ on the sum. It found the $i=2$
  example (.01+.01 of 6, small follow-up .01+.00 of 4).
  The formula is proved by direct multiplication.
* `avg.py` inspected the two-center midpoint for nine short
  initial words at $n=10,11$ (.01+.01 of 4, repeated
  .01+.00 of 4). `equal.py` tried cancellation of a further
  coefficient at $i=1,2$, length caps 6 and 9, cutoff $.37$
  on each limiting arm. The extra match used the two opposite
  values of
  $(-1)^{|P|}(\bar\rho,1)B_C(\rho,1)^t(\rho,1)B_C(\rho,1)^t$,
  with the conjugate $\bar\rho$. No irrational sum passed
  (.32+.02 of 6). `iterB.py` then tried using each example
  as the next prefix pair, for $n=0,\ldots,4$ with binary
  words through length 11, and $n=0,\ldots,3$ with ternary
  words through length 8. Some ternary matches at $0,1,2$
  (.32+.01 of 5) did not give an infinite construction.
  A sample of nine matrix pairs at indices 0 through 8 took
  .01+.00 of 3.

Open questions include whether one fixed height can attain
the full arm dimension at $\theta=2/3$, and, most importantly,
how to show the uncovered length in (20) tends to zero on the
entire Berstein interval.
