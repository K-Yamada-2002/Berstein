# Checks, examples and limits

## Standard input and quantifiers

The only ergodic theorem needed is the pointwise ergodic theorem
for a probability preserving shift. See e.g. Clara Löh,
[Ergodic Theory of Groups, Theorem 2.2.9](https://loeh.app.uni-regensburg.de/teaching/erg_ss2020/lecture_notes.pdf).
For the bounded functions used here the average preserves the
integral by dominated convergence. Its limit is the conditional
expectation over the invariant sets, since the same integration
works on each invariant set.

* The graph upper estimate applies after the projection of **all**
  approximate pairs, with no requirement on the original
  continued-fraction languages besides the digit bound. In particular
  we do not assume a priori that near-maximizers are near the
  actual exact *guarded* fiber at the same scale.
* The uniform sample in (5) has one word per distinct intervening
  path. Its conditional probabilities are computed before observing
  any slack event. The likelihood argument (13) also takes place on
  the full limiting law. Restricting that law at the outset to good
  cuts could bias the next digit.
* The original entrance need not recur. The initial cut $a$, the
  length of context $k$, the return length $m$ and the sampled
  length $n$ are different. We choose a context first, then an
  arbitrarily long return length, then use a sufficiently large
  sample to realize its finitely many tests. Only one entrance is
  used to support all the loops.
* One may impose any fixed pair of digit prefixes in (1) and (2)
  throughout. The projected pairs still share those prefixes by
  separation for small $r$. Taking occurrences at a fixed minimum
  distance from the sample start makes the chosen entrance retain
  them. The resulting constant may depend on the fixed prefixes.

## Two small examples

The following [generator](examples.py) and
[direct matrix check](check_examples.py) illustrate the last
part of the proof. The checks are separate from the proof that
finite systems approximate the dimension. They use integer and
rational operations only.

```sh
set -eo pipefail
a=research/2026-12-28-rational-dimension
python3 -BS "$a/examples.py" | diff -u "$a/examples.json" -
python3 -BS "$a/check_examples.py"
```

Both completed with Python 3.12.2. For each $q$ the
[output](examples.json) uses a central 3 followed on the two
arms by the indicated entrance, then either of two length-12 pairs
at every step. For $q=41/10$ only binary arms are used, and for
$q=43/10$ the arm graphs exclude $131$ except at the marked
center. When using the ternary invariant interval $[1/4,4/5]$,
a 3 with at least one arm starting with 2 or 3 has height at
most $3+4/5+4/9=191/45$. The first arm digit has the central 3
available as its inward neighbor. Digits 1 and 2 have height
at most $18/5$.

For a bilinear form $P$ on the two tails the matrix check uses
$M_u^T P M_v$ at the two prefixes, where $M_u$ represents $F_u$.
It checks the entrance from the exact equation, then invariance
up to sign of the residual form under every loop. The residual
form has a zero in the unit square by corner signs. Therefore
every concatenation has exact central height by shrinking of
both cylinders. The largest single loop continuant is 4,211
and $4\cdot4211^2<2^{27}$. Both examples give a strict family
of dimension greater than $1/27$.

## Consequences of the stronger existing numerical inputs

* For $q=4.1$ the [paired chart](../../theory/verified/sharp-pressure-410.md)
  and the [dimension enclosure](../2026-12-28-scales/README.md)
  place the common dimension in
  $(0.24449384479379,0.24449384479380)$.
* For $q=4.3$ the [separate inner and outer tests](../2026-12-25-fiber-430/README.md)
  give $0.315<\delta<0.317$. One need not identify its exact
  fiber with either graph for the equality of dimensions here.
* At all the [rational trace levels](../2026-12-28-traces/README.md)
  the common dimension is greater than $1/201$ for both the
  classical and the ternary families. The equality concerns
  each family's own dimensions, without identifying the two
  dimensions across families.

The numerical ranges in this list use the cited earlier records.
The example checks above do not re-establish those ranges.
The next question is whether returns for the strict families can
be connected to a common low-height component in a way that
produces variation on each side. Outside the rational case even
the finite equation graph generally ceases to be available.
