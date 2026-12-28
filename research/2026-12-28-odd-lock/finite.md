# The two finite families

Use [the statement](README.md) and [the directed estimates](directed.md).
Let $T=4.12738$. To prove a proposed minimum below $T$ we may
restrict to $H\le T$. Put
$$
       P_n=(13233132)^n1323313,\qquad Q_n=W^n3313 .
$$
In the forward reading the last matching digit must be phase 3
and the first differing digit is 3 instead of 2. In the reverse
reading the first differing digit is 1 instead of 2, at phase 3
or 0 in the reversed period. These correspond to the original
phase 4 or 7 **immediately before** the match. Thus the match
begins at phase 5 or 0 and has precisely the indicated form if
it has length at least 12.

## Extremal tails and the lower bounds

Write $x,y$ for the left and right exterior fractions in the
original orientation. Their first digits are 1,3. The tests
in [runs.py](runs.py) use past truncation 32, another 30 digits
for necessary exclusions, and 32 copies for testing periodic
padding. At the right boundary the 12 digits before the departure
already imply $y\le Y$. For $Q_n$ the first 12 digits of the match
in the opposite reading also imply $x\ge X$. At index 6 of $Q_n$,
numbering from 0, the arms are
$$
       F_{123133}(x),\qquad F_{23313}(F_{21323313}^{\,n-1}(y)).
$$
They are respectively increasing and decreasing. This gives $D_n$
and forces both equality tails.

At index $8n+1$ of $P_n$ the arms are instead
$$
             F_1(F_{23133231}^{\,n}(x)),\qquad F_{23313}(y).
$$
Both decrease. We need the largest possible left exterior, which
is constrained by heights at the **other** end of the match.

* For $n\ge2$, use just the first 23 digits of $P_n$, read in
  reverse, as the past at this end. If $H\le4.1273712970176547$
  the tail starting 1 must be at most $X_*$. The displayed cap
  is strictly above $R$. As in the directed proof, every first
  improvement of the proposed word is impossible. Include the
  31-digit stem before counting the periodic contexts. There are
  42 tests.
* For $n=1$, the proposed maximum is below $4.12737127335$.
  Under this smaller cap, 8 out of the 9 three-digit beginnings
  of $x$ are excluded, leaving `113`. At index 9 the minimum over
  this left cylinder and each of the 26 four-digit beginnings of
  $y$ starting 3 other than `3313` exceeds the smaller cap.
  Thus $y$ must start `3313`. Include those four digits in the
  past at the left exit. The 42 first-improvement tests now
  give $x\le X_*$ in this case too.

This proves the bound $C_n$ under the respective caps, and shows
that equality forces $x=X_*,y=Y$. The caps suffice since $C_n<R$
as proved below and $C_1$ passes its own rational check.

## Verification of the maxima

In the candidate words the exteriors cost less than 4.1271.
This uses the minimum lengths of the corresponding fixed prior
contexts, 12 on the right and 12 or 15 on the left. It holds also
with the eventual periods stopped after any number of repetitions
at least 32, followed by the endings of the directed proof and
all 2s. The windows of radius 32 cover the whole stem, both
boundaries and all phases by testing those 32 repetitions.

For $n=1,2$ the [rational enclosures](finite.txt) check every site
of the matched word, using 20 copies of the left period after any
stem, and 30 copies on the right. Each of the four proposed maxima
is strictly larger than the bound at every other position.
For $n\ge3$ we use the following uniform comparisons.

* Any 14 matching digits in either reading order give a cylinder
  of diameter less than $2\cdot10^{-11}$, by all 16 phase tests.
  At the first 14 sites there are at least 14 further matching
  digits on the right. Compare with the unilateral entry having
  an infinite periodic right side. At all later sites compare
  with an infinite periodic left side. The error is bounded by
  this diameter in each case.
* For the entry of $P_n$ use the unilateral word with $X_*$,
  whose old sites have height below 4.127371296666. For the
  departure of $P_n$ omit the stated peak at distance 6 and
  the remaining old sites have height below 4.127368. Even with
  the diameter error both are below $C_2$.
* For the entry of $Q_n$ omit the peak at distance 7. All other
  old sites have height below 4.127368. For the departure use
  $R$. Both bounds with the error added are below $D$.

For the unilateral calculations it suffices to check 16 sites
and $H_0$, by the monotone contraction in the directed proof.
The second copy includes the immediately preceding instance of
any omitted phase. Thus the displayed critical sites indeed give
the maxima.

## Limits and a bound on match length

The maps $F_{23133231},F_{21323313}$ are increasing, with positive
fixed points starting in 2. Since $X_*$ starts in 1, its orbit
under the first decreases to the fixed point. Since $Y$ starts
in 3, its orbit under the second increases to the fixed point.
The outer maps in the formulas for $C_n,D_n$ decrease, proving
strict increase to $R$ and strict decrease to $D$, respectively.
The limits also follow by sending the other end to infinity at
the stated maximizing site.

Set $\lambda=(1523+195\sqrt{61})/2$. Both period matrices have
determinant 1 and trace 1523. For either period map $f$ with
fixed points $z>0>z'$,
$$
     \frac{f^n(x)-z}{f^n(x)-z'}
       =\lambda^{-2n}\frac{x-z}{x-z'} .
$$
Consequently $R-C_n$ and $D_n-D$ are each asymptotic to a strictly
positive constant times $\lambda^{-2n}$. For $C_1\le t<R$ the
largest finite maximal match in $X_t$ has length exactly
$$
       8\max\{n:C_n\le t\}+7
       =\frac{4}{\log\lambda}\log\frac1{R-t}+O(1)
       \quad (t\uparrow R).
$$
There is also no match infinite to the left but finite to the
right at these heights. A match longer than this bound must
therefore continue forever to the right.

## Limsups

For a one-sided expansion with infinitely many specified maximal
matches, take a centered limit at such occurrences. Under a finite
limsup the digits are eventually bounded, and the mark and both
mismatches persist. All heights of the limit are bounded by the
limsup. For unbounded lengths of finite maximal matches, take
the limit at their right end instead, obtaining a departure from
a periodic past. The lower bound is then $R$.

Conversely fix $n$ and use the minimizing word. Keep more and more
of its terminal periods on both sides, adding the safe endings
and long 2 padding. The central coefficients converge to the
prescribed ones. Every exterior site has the uniform bound above.
Concatenating successive blocks with growing runs of 2 between
them realizes the stated limsup, by comparison in each fixed
window with an individually padded block. For unbounded lengths
use $P_n$ with $n$ increasing. The errors on the entire lengthening
core tend uniformly to zero, since the distance to the changes at
the two truncations tends to infinity. The same argument with
$Q_n$ gives limit $D$. Each bound is also a limit of maxima of
periodic repetitions with arbitrarily long 2 runs, by the same
uniform comparison. This gives membership in $S$ by the
[component criterion](../2026-12-28-components/support.md#2-principal-heights)
and membership in both ternary spectra. For the Markov realization
of $R,D$ one can equally use the unilateral minimizers.
