# Identifying the large component at fifteen left endpoints

Use the 15 exact arms from [the arithmetic examples](../2026-12-28-conjugates/examples.md).
Write $t$ for one of the left endpoints. Every one of these gaps
has the same left endpoint in $L$ and in $M$. We prove
$$
 t\in S,\qquad
 \dim_H G(t)=\dim_P G(t)=d(t)>11/20.
$$
This also proves nonisolation, so the sharp conclusions in the
[approximation rate theorem](../2026-12-28-conjugates/rates.md) apply.
The nine lower examples lie below $4.082$, so we give the graph
argument there separately.

Each centered realization in the cited certificates has two
eventually periodic exterior arms $U\overline P,V\overline Q$.
For each **outward** period $P$ the
[join test](../2026-12-28-conjugates/join.py) verifies an exit from
the periodic orbit to all 2s, with bilateral height at most $t$.
Write $P$ for either period and read in the direction of the exit.
The cut follows whole copies of $P$ and possibly its first
digit, as specified by `phase` in [join.json](../2026-12-28-conjugates/join.json).
The other side of the seam is all 2s. To check a height with
17 known digits on each side, evaluate each fractional prefix
at zero. The length is odd, so this gives an upper bound.

* Each window within 17 positions of the cut is checked directly
  against a strict lower bound for $t$ from [examples.py](../2026-12-28-conjugates/examples.py).
  Sites farther into the 2s are harmless by the same bound or by
  $2+x+y<4$.
* Farther back, the window is a periodic phase. Except in the
  rank-one case all phase upper bounds are strictly below $t$.
  For rank one, the two periods are rotations or reversals of
  the [periodic maximizing word](../2026-12-28-largest/ends.py).
  At every phase where the window estimate is insufficient, the
  first digit changed on the way to the 2s **decreases** the
  corresponding outward fraction by alternating order. The
  comparison uses the actual first mismatch. Its parity persists
  for all earlier copies because the period is even.
  The inward fraction is unchanged, so this gives the asserted
  bound even at a maximizing phase.

The left exit, read backwards, connects the constant 2 cycle
to the left periodic part of the centered word. The right exit
connects its other periodic part back to 2. In any graph
$A(u,k)$ with $u>t$, all three bilateral paths are present.
Use enough complete periods to match their vertices of length
$2k$. Thus the centered word lies in the principal component,
and $m_j\ge t$ for every graph in the
[nested construction](support.md). This uses graph concatenation
at each fixed radius. We do not require a simultaneous cut at
a fixed length for every radius.

For the nine examples near 4.08, take thresholds just above
$t$ and sufficiently large radii that all path heights are
below 4.4. Then every path uses ternary digits, since a 4
would give a height greater than 4.4 in this alphabet.
A 1/3 split in a component allows interpolation by $2^\infty$
without any other bridge. Any nonprincipal component therefore
has a reading direction in which each state allows at most two
next digits. Its dimension is at most that of the binary
continued-fraction set. Indeed for any fixed prefix, the sum
of $Q^{-2s}$ over length-$n$ extensions from such a tree is
bounded by the sum for all binary extensions. Induct on $n$,
first using binary sums for each child, and then replacing
the allowed digits in increasing order by 1 and 2 (or just 1)
in the sums. Each continuant is nondecreasing in every
digit. The known [binary pressure check](../../theory/verified/check-binary-pressure.py)
gives a strict upper bound $11/20$, and the principal component
still has dimension strictly above $11/20$. The comparison of
principal dimensions, strict drop and construction in Sections
1–3 of [the support proof](support.md) now apply unchanged.
This establishes the conclusion at all 15 endpoints, without
extending the $4/25$ bound to thresholds below its hypotheses.
