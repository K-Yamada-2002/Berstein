# Realizing a whole neighborhood of a padded maximum

Let $h_i=a_i+[0;a_{i-1},\ldots]+[0;a_{i+1},\ldots]$ and
$H=\sup_i h_i$. Let $E$ be the set of maxima of finite words
padded on both sides by infinite strings of 2s.

**Lemma.** Every $t\in E\cap(4.4,5)$ belongs to the interior of
$L\cap M$. The central word and the digits of the original padding
up to any prescribed finite distance may be retained. If the
original word is ternary then the interval is in $L_3\cap M_3$.

The digits are at most 4. At digits 1 and 2 heights are below 4.
Keep a long finite pad of 2s at each end and after these pads
allow the independent tails $x,y\in K$ of the
[projection lemma](projection.md), read outwards. Every **new**
position with digit 3 has height strictly below 4.4, uniformly.
Indeed its neighbors and next neighbors are ternary. If a neighbor
is at least 2 the two fractions sum to at most $1/2+5/6$.
Otherwise the next neighbors are 1 or 2 by `1313` and `3131`,
and at least one is 1 by `21312`. Therefore the upper bound on
the sum is $11/17+17/23<1.4$, using the common invariant interval
$[1/5,5/6]$. All the relevant short words are legal across the
junction since the padding is long, no forbidden word starts
with two 2s, and the list is closed under reflection.

The old sites of height below $t$ remain uniformly below it, by
contraction through these pads and finiteness off the 2s. The
word before the changes is nonperiodic since $t>4.4$ and it is
eventually constant in both directions. By the
[three-height identity](../2026-12-25-height-multiplicity/README.md)
there are at most two maximizing sites. At one such site $i$, the
height as a function of $x,y$ is a constant plus
$A p_r(x)+B p_s(y)$ by the continuant formula, with $AB\ne0$ and
$r,s\in[0,1]$. Here $A,B$ are the signed inverse squares of the
two denominators. The reference fractions are both $\alpha$.
In the case of a unique maximum the first projection radius now
suffices, shrinking the interval if necessary.

Suppose $i<j$ are both maximizing. For a change $u$ of the left
fraction at $i$ and $v$ of the right fraction there, we have
$$
 h_i-t=u+v,\qquad h_j-t=(-1)^{j-i}(c u+d v),
 \qquad 0<c\le25/36,\quad d\ge36/25 .
$$
Indeed the left fraction at $j$ is obtained from the one at $i$
by extra digits with absolute derivatives at most $25/36$ on the
invariant interval. On the right apply the same argument in the
opposite direction. The bounds concern secants, so no linearization
error is involved. For every sufficiently small $\delta$ of either
sign, use the second projection radius to impose
$$
 u+v=\delta,\qquad (-1)^{j-i}v<0 .
$$
The strict sign on $v$ just prescribes a sign on one physical
tail by monotonicity, and $|v|$ is bounded below uniformly for
the fixed pads. Thus
$$
 h_j-t\le (25/36)|\delta|-(36/25-25/36)|v|<\delta
$$
after a further uniform reduction of the radius. The new maximum
is $t+\delta$, attained at $i$.

This proves the claim for $M$. For $L$, make copies of the
central word with longer and longer truncations of the chosen
tails on both sides. Close each truncation outwards with a 2
unless it ends in `2131`, in which case append `12`. This
preserves legality and allows arbitrarily many further 2s.
Join the copies with growing runs of 2s, respecting orientation.
The bound at every new 3 still applies, including at the ends
of the truncations. The original finitely many central positions
converge in height to those in the chosen realization and all
other sites stay uniformly below $t+\delta$. The forward limsup
is exactly $t+\delta$.
