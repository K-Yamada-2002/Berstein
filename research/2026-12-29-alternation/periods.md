# Minimum at each period and maximal frequency near onset

Use the [same gaps, visits and thresholds](thresholds.md).
Let $T_p$ be the least $H$ of a bilateral sequence of period
$p$ having a visit. Allow a shorter least period, and take
$+\infty$ for an empty family. A nonempty family has a minimum,
since fixing any finite upper bound on $H$ bounds every digit.
Let $\Lambda=2665+12\sqrt{49321}$ and
$\kappa=(\log\Lambda)/6$.

## Classification

* For $1\le p\le39$, $T_p>E=4.5217474919$. No decision about
  visits above $E$ is needed here.
* For $p\ge40$, $R<T_p<E$. The minimizing sequence is unique
  up to shift and reflection, and has least period $p$.
  For $40\le p\le67$ use [short.txt](short.txt), line $p-39$,
  starting with a visit. The maximum is at distance 9 for the
  first nine rows and 18 for the rest.
* For $p=68+r+24k$ with $0\le r<24$ and $k\ge0$ use line
  $r+1$ of [bridges.txt](bridges.txt) for $z_r$ of length $24+r$.
  Write $A=[A_0;\alpha]$, $B=[B_0;\beta]$ as in the common proof.
  A tilde reverses a word. Use the period
  $$
     W\,\alpha^k z_r\,(\widetilde\beta)^k,\qquad
     W=\widetilde B_0\,3\,UU\,A_0 .                           \tag{9}
  $$
  The displayed separate 3 is a visit. The maximum is at the
  final 3 of $UU$.
* In either table the numerical value is given exactly by
  $\sqrt{\operatorname{tr}([w])^2-4(-1)^p}$ divided by the
  smallest upper right entry of the rotated digit matrices of
  the indicated word $w$. See the
  [periodic formula](../2026-12-28-largest/short.md).
  In particular, uniformly as $p$ grows,
  $$
   T_p-R\asymp
       \begin{cases}
       e^{-\kappa p} & p\equiv10\pmod{12},\\
       e^{-\kappa p/2} &\text{otherwise}.
       \end{cases}                                            \tag{10}
  $$

## Short periods

A periodic sequence under the ceiling $E$ with a visit cannot
have the arm $X$ because this would give the periodic sequence
of maximum $P$ with the visited site at height $P$. Hence we
can orient the visit with the departing arm to the right and
use Section 3 of the common proof. Its index $n$ satisfies
$9n<p+9$, since otherwise the first $p+9$ digits of $U^n$
give period 9 everywhere by reduction modulo $p$.
By $B\le y\le Z$ the inward arm starts with their common
15 digits. Also the departing remainder $u$ satisfies
$$
 A\le u\le X+(E-P)+(Y-B)/859^2<X+3\cdot10^{-10}.
$$
Among the larger first differences within 18 digits of $X$
only the 14th digit changed to 3 allows this range. This last
test uses greedy lower bounds even in the larger 17-ban graph.

The independent [short-period checker](short.py) therefore has
a fixed block of $30+9n$ digits. If this fills or exceeds the
period, check compatibility and test the resulting word. Otherwise
extend either arm by one digit until the period fills. At an
intermediate stage enclose $u,y,g^n(y)$ by the known digits
followed by $[1/5,5/6]$. Discard an enclosure disjoint from
$u\ge A,\ B\le y\le Z$, or for which
$$
        3+u+g^n(y)
$$
already exceeds the comparison height. Use the proposed minimum
for comparison when supplied and $E$ otherwise. The best
lower bound for each summand can be taken separately. For the
second summand after 3 this includes $g^n(y_n)$.
The selection of the wider range for extension affects only
the order of the test.

Test all remaining complete words by comparing **squares**,
including membership in gap 3 at the specified position. No
candidate at an unresolved endpoint comparison is accepted or
discarded. There were 116 direct tests, 222 incompatible overlaps
and 235 splits. The set meeting the comparison in the chosen
orientation is empty at lengths through 39 and consists of the
specified word thereafter. Every indicated maximum occurs once
per period, giving the asserted least period.

## Uniform comparison for (9)

We give details since the two summands being compared differ
very little from two fixed quadratic numbers. The proof uses no
floating-point comparisons. Set $\eta=10^{-21}$.
By [the threshold formulas](thresholds.md#3-leaving-the-period),
$$
       R+\eta < \min(R_4,S)<E .
$$
At a visit with $H\le R+\eta$ in a periodic sequence this forces
index 2. The height at the distinguished site 18 is
$$
        3+u+g^2(y),\qquad u\ge A,\quad y\ge B.
$$
Both differences $u-A$ and $g^2(y)-g^2(B)$ are nonnegative.
The reference level $R$ is $3+A+g^2(B)$. The corresponding
outward digit strings at site 18 have reference values
$$
        [H_1;\alpha]=A,\qquad [H_2;\beta]=g^2(B),\qquad
        H_1=A_0,\quad H_2=VV B_0.
$$

We show below that the proposed minimum is less than
$R+\eta\Lambda^{-2k}$. Any word no higher must agree in both
directions at site 18 with the corresponding heads and at least
$k$ full copies of the two cycles. Indeed the gap between
consecutive one-digit intervals on $[1/5,5/6]$ exceeds $1/50$.
The continuant $Q$ of each required prefix is at most
$2\cdot315000000\,\Lambda^k$. For this use the checked head
denominators, the continuant product formula, and the fact
that the bottom right entry of a positive matrix is at most
its leading eigenvalue. Both cycles have length 12, determinant
one and trace 5330. A difference within the prefix would
give an error of at least $1/(200Q^2)$ by the derivative
bound on the common part. This exceeds $\eta\Lambda^{-2k}$.
These prescribed digits leave precisely the unknown bridge
$z$ of length $24+r$.

### Comparing one pair of bridge prefixes for all $k\ge1$

In one arm let $H$ denote its head, $w$ its cycle,
$\xi=F_w(\xi)$ its periodic value before the head.
Consider the difference
$$
 D_k(t)=F_{Hw^k}(t)-F_H(\xi),\qquad t\in J=[1/5,5/6].
$$
If $L_k(t)$ denotes the denominator of the raw matrix for
$Hw^k$ evaluated at $t$, the determinant identity gives
$$
 D_k(t)=\frac{(-1)^{|H|}(t-\xi)}
                   {L_k(t)\Lambda^k L_0(\xi)}.                 \tag{11}
$$
The sign is independent of $k$. Put $N_k=L_k(t)/\Lambda^k$.
The matrix relation gives exactly
$$
  N_k=N_\infty+\Lambda^{-2k}(N_0-N_\infty),\qquad
  N_\infty=\frac{N_1-\Lambda^{-2}N_0}{1-\Lambda^{-2}} .
$$
If $d=Q_H$, then $N_0\le2d$, $N_1>4100d/5330$ by the
cycle matrices, hence $N_\infty>.7d$ and
$|N_0/N_\infty-1|<2$. Since $5329<\Lambda<5330$,
$|N_1/N_k-1|<10^{-6}$ for $k\ge1$. Thus each nonnegative
$D_k(t)$ multiplied by $\Lambda^{2(k-1)}$ lies between
$1\pm10^{-6}$ times $D_1(t)$, including the common zero.

For $k=0$ use $D_0$ directly. For $k\ge1$ compute the interval
for $D_1$ with the given bridge prefix followed by $J$. In both
comparisons enclose $F_H(\xi)$ by 256 digits. Once the bridge
is complete, include the first fixed 12 digits after it on each
side if $k\ge1$, or the next full copy of $W$ (in the appropriate
direction) when $k=0$. The validity of these 12 digits is
independent of the positive $k$. The sum $m$ of the two upper
bounds for the proposed bridge, each enlarged to at least zero,
satisfies
$$
   (1+10^{-6})m \cdot 5330^{2\min(k,1)}<\eta .
$$
This proves the promised estimate at site 18, even if a summand
in the proposal had negative error.

[The comparison](bridges.py) starts from two empty prefixes of
$z$ and its reverse. At each node discard if either upper bound
is negative. Otherwise let $l$ be the sum of the two separate
lower bounds, each enlarged to at least zero. Discard if
$(1-10^{-6})l>(1+10^{-6})m$. If the bridge is incomplete, extend
one of the two prefixes by each of the four digits. The lengths
always sum to at most $|z|$. Across the 24 residues each of the
two tests, $k=0$ and all $k\ge1$, has 864 splits, 1,918 discards
by the sum and 674 by signs. The only surviving leaves are the
24 proposed bridges.

### Validity of the proposed words

At the visit and at distance 9 the radius-23 enclosures give
a value in gap 3 and a value below $4.5217474918$, respectively.
Except at those sites and at 18, every radius-16 upper bound is
below $4.5217$. Check these windows for $0\le k\le3$.
For $k>3$ the first two windows are unchanged because 36 digits
of each cycle suffice. A radius-16 window cannot meet both
$W$ and the bridge across such a stretch. Those meeting either
piece are already checked for $k=3$, and each phase wholly
inside a cycle occurs for $k=3$ or in the pure cycle. For the
latter case the pure cycles are also covered by the phase
tests for $A,B$ in [the common proof](thresholds.md#4-attainment-and-the-other-sites).
The upper bound at site 18 was proved by (11). The value there
cannot be below $R$, since the other sites are strictly below
$R$ and the word is periodic with a visit. Equality would force
the nonperiodic pair $(f^2(A),B)$, so the value is strictly larger.
Hence the maximum is unique and the period is least. This
completes the comparison.

## Frequency

For $c>R$ let $D(c)$ be the supremum, over all sequences with
$H\le c$, of the upper density of visits on the positive integers.
One may also use upper Banach density, taking a supremum over
the starting position inside each length. Then
$$
       \frac1{D(R+\epsilon)}
             =\frac{\log(1/\epsilon)}{\kappa}+O(1)
                          \quad(\epsilon\downarrow0).           \tag{12}
$$
To see the upper bound on frequency, take $\epsilon<\eta$.
Apart from at most two visits with the exactly periodic arm $X$
(the one-sided exclusion in the [visit proof](visits.md) applies
at $H\le E$), every visit has index 2. The two summands at site
18 then differ from their reference values by at most $\epsilon$.
As in the head comparison, both arms must agree with the reference
to at least
$$
           J_\epsilon=\log(1/\epsilon)/\kappa-O(1)
$$
digits, counting also the fixed displacement back to the visit.
Indeed $k$ cycles cost $\Lambda^{-2k}$ up to a constant.
No other site in that reference word has height in the closure
of gap 3. More precisely they are all uniformly separated from
it, by the bounds at 9 and 18 and the 4.5217 estimate elsewhere.
Thus no other visit can lie within $J_\epsilon-O(1)$ positions.
A fixed window suffices for this last comparison and ranks 1,2,4
are already excluded.

It follows that a period-$p$ word with a visit has excess at least
a constant times $e^{-\kappa p}$. When $p\equiv10\bmod 12$ the
listed bridge continues the cycle $\alpha$ exactly, with phase
at the next core agreeing with $\widetilde\beta$ on the left.
The overlap is possible because $(\alpha\alpha)[2:14]$ in
zero-based, half-open notation is precisely $\widetilde\beta$.
The reference matches in each direction out to $p-O(1)$ digits.
The continuant bound in the opposite direction
$Q_{\alpha^k},Q_{\beta^k}\gg\Lambda^k$ follows by diagonalizing
the positive matrices. Thus the excess is $O(e^{-\kappa p})$
by the derivative bound. Choosing such periods at the next
available length yields the lower frequency bound in (12).

At other residues both arms cannot agree to more than $p/2$
plus a fixed number of digits towards successive copies of
the same oriented visit. This would force a full 12-letter
overlap of their periodic parts between the cores. The only
matching phase is 2 by [the rotation check](entries.py).
It requires $p-44\equiv2\bmod12$, which was excluded. Hence
$J_\epsilon\le p/2+O(1)$, proving the corresponding lower
bound in (10). The comparison with $\eta\Lambda^{-2k}$ already
gives the upper bound for these residues.
