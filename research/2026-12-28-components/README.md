# A dimension dichotomy for Lagrange constants and the component of the all-2 word

28 December 2026 JST. Base `329730c50804979950e9892cc57b6ff54635f202`.
Upstream `3d149dc34f94e67fee0bd2a9a51642a9ba8fd537` unchanged.
The arguments build on the [ternary interpolation checks](../../theory/verified/2026-12-27-pressure-support/proof.md)
and the [gap-endpoint analysis](../2026-12-28-conjugates/README.md).
There is no assertion of priority.

## Improved bounds

The [past-dependent interpolation test](refinement.md) lowers the
small alternative to **.08 throughout $I$ and .06 on the conjectured
interval**. On the latter the exceptional parts of $L$ and $M$
have packing dimensions at most .12 and .739 respectively. The
original proof below is retained for the basic dichotomy, for the
nonadjacent cuts and for the simple-cycle conclusion.

## Statements

For the classical Markov sublevel $X_t=\{u:H(u)\le t\}$ let $d(t)$
be the Hausdorff dimension of its one-sided continued-fraction
projection. Use either direction, by reversal. This is **arm dimension**.
Write
$$
 S=\{t:d(t-\epsilon)<d(t+\epsilon)\text{ for all sufficiently small }\epsilon>0\},
 \qquad
 G(t)=\{\alpha\in(0,1)\setminus\mathbb Q:\lambda(\alpha)=t\}.
$$
Let $I=(4.082,4.52173)$. All the following statements about $S$
are relative to $I$.

**Theorem.** At each $t\in I$ exactly one of the following occurs.

1. $t\in S$. Then $t\in L\cap M$ and
   $$
     \dim_H G(t)=\dim_P G(t)=d(t)>11/20.
   $$
2. The function $d$ is constant in a neighborhood of $t$.
   Then $\dim_P G(t)\le4/25$, including the case of an empty level.

Moreover, on $I$,
$$
 \dim_P(L\setminus S)\le 8/25,\qquad
 \dim_P(M\setminus S)\le 22/25 .
$$
The constants here are uniform and are not claimed to be optimal.
They bound packing dimension of the indicated differences, not
upper box dimension of their closures. The second difference
includes points of $L$ outside $S$, so comparison with bounds for
$M\setminus L$ alone requires caution.

On $(4.082,4.116)$ and $(4.217,4.32)$ we obtain a stronger
description. Every point of $L\setminus S$ there is isolated in
$L$. On these two open ranges $S=L'$ and
$\dim_P(M\setminus S)\le\sup d$ over the range in question.

[Proof of the finite graph bounds](interpolation.md).
[Proof using nested components and continuants](support.md).
[Checks and numerical inputs](replay.md).

## Consequences

* On $[4.1,4.52]$, Berstein's conjecture is equivalent to
  **any one** of the following three statements throughout the interval.
  * $d$ increases strictly.
  * $\dim_H G(t)>4/25$ at every point.
  * Every point is approached, to arbitrary precision, by maxima
    of periodic words containing arbitrarily long runs of 2, with
    the two requirements simultaneous.

  For necessity of the first condition, an interval on which $d$ is
  flat could meet $L$ in dimension at most $8/25$ in its interior.
  Conversely strict increase gives membership in $S$ even at the
  two ends by approaching from inside. See [the support proof](support.md)
  for the other equivalences. These are reductions. None of the
  equivalent assertions has been proved on the whole interval.
* In particular the known interior interval on the right has
  $\dim_H G(t)=d(t)$ at every point, including its included ends.
  The same equality holds at all 15 [gap examples](../2026-12-28-conjugates/examples.md)
  by the [periodic joins](joins.md). For every such left endpoint
  the [deficit dimension formula](../2026-12-28-conjugates/rates.md)
  is therefore unconditional with $D=d(t)$, including its strict
  positive lower bound.
* The use of the full four-digit alphabet is necessary at the
  high end of this range. In particular a proof that used the
  absence of a digit 4 throughout $I$ would not justify these
  conclusions.
