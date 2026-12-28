# Return order when the two parities have unequal limsups

Here the slack may be arbitrarily small. No finite computation or
particular digit bound is required. Let $(a,b)\cap L=\varnothing$,
$H(w)\le b$. Suppose along the positive half of $w$ the even limsup
is $b$ and the odd limsup is strictly less than $b$. The positions
may also be reflected or the two parities exchanged.

**Conclusion.** Give each digit the color of its index, and order
the digits increasingly at even indices and decreasingly at odd
indices. For every sufficiently long recurrent colored block, the
pairs (preceding context read backwards, following context read
forwards) recurring with it are totally ordered by the product of the
two lexicographic orders. In particular the number $p(n)$ of colored
length-$n$ blocks recurring arbitrarily far to the right is eventually
an affine function of $n$. Among bilateral limits at even centers
attaining $b$ there are only finitely many words.

These conclusions concern a single ray with an **exact** upper
bound. For the interval of [the main statement](README.md), the
two limsups in this situation must be within $10^{-4}$ of each
other. The following proof also applies at other heights.

## Proof

Use cuts immediately before the first letter of a fixed recurrent
block. Suppose two recurrent pairs of finite contexts are inverted.
We can use both on the original ray, in either order and arbitrarily
far apart. At the first cut $i$ take the **larger** past and the
**smaller** future. At the second cut $j$ take the smaller past and
larger future. These strict comparisons persist for the entire
half-infinite strings by the first differences. A reversal of a
context reads each digit with its original color. We may arrange
that the segment contains, well inside, an even height greater than
$(a+b)/2$. Indeed there are arbitrarily late occurrences of the
first pair, then high positions, then occurrences of the second pair.

Repeat $w_i\ldots w_{j-1}$ periodically. Its length is even.
The future at the second cut is now strictly smaller in the colored
order. To see this, prepend the segment repeatedly to the old future
there. The first step gives the old future at the first cut and is
strictly decreasing. Prepending an even number of digits preserves
the order, so the limit is at most that first step. The past at the
first cut likewise becomes strictly smaller by prepending the reversed
segment. At every even center in the segment both exterior changes
strictly decrease its Perron height, by the alternating order.

For the odd centers a common **preceding** part is needed as well as
a following part. To ensure both, make the two cuts in the *middle*
of the specified long common block, moving them by the same offset.
The inversion persists, as the fixed common letters simply change
the lengths before the first differences. Choose the block so long
that the agreement on both sides of the cuts bounds all odd height
changes by less than half their eventual slack. This works also at
a seam, since the segment is longer than the common block and the
periodic labels there copy the required digits. The high even position
well inside stays above $a$. Thus the resulting periodic value lies
in $(a,b)$, a contradiction.

For a long recurrent block $v$ write $L_v,R_v,E_v$ for its recurrent
left, right and two-sided one-letter extensions. The chain property
gives $|E_v|\le |L_v|+|R_v|-1$ by summing the increments of the
two ranks. Hence
$$
 p(n+2)-2p(n+1)+p(n)=
 \sum_{|v|=n}\bigl(|E_v|-|L_v|-|R_v|+1\bigr)\le0
$$
for all sufficiently large $n$. The nonnegative integer first
differences are eventually constant, since every recurrent block
extends on the right. Finally, two limits with the same fixed long
central block are comparable on both sides by the chain property.
Any strict difference changes the even central height strictly in
the corresponding direction. There is at most one attaining $b$ per
block. This proves the assertions.

An affine complexity bound does not imply periodicity in general.
The argument does not show that the two limsups must always be equal.
