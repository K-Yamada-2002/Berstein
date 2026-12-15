# Sharp relative gaps at a lower corner

Use the [entry and notation](README.md#the-two-entries) of this run.
Write $m=\min K$ and translate the two arm sets by their own minima,
giving compact nonnegative sets $E,H$ with $K=m+E+H$. Greedy digit
order gives
$$
 m=3+[12211\overline{1311}]+[11132\,1311\overline{2313}]
   =4.34309388284051677\ldots.
$$

For $A$ containing $m$ let $G(A)$ be the limsup of $(b-a)/a$ over
$0<a<b\to0$ with $(m+a,m+b)$ disjoint from $A$, taking zero when
there are no such intervals. Then
$$
 G(K)=\frac{pq}{p+q}-1=0.61410029595168\ldots,
 \qquad G(K^+)\le 0.585.
$$
Here $K^+$ adds to $K$ the specific realizations in section 4.
All belong to $L_3\cap M_3$ and respect the 17 bans of #88 on each arm.
Thus the latter upper bound applies to the common spectrum too.
We do not obtain a positive lower bound on $G(L_3\cap M_3)$.

[Exact rational comparisons](corner.py) · [receipt](corner.json).
Every decimal in a floor field, or in the lists of limiting ratios,
denotes the left endpoint of a cell of width one unit in its last place.

## 1. Two one-sided ratios

At depth $j$ beyond a root prefix, follow the minimizing word to that
depth and sort the allowed children in order of increasing physical
value. If at least two children exist, denote by $A_j$ the distance
from the arm minimum to the **maximum** of the first child, and by
$B_j$ the distance to the **minimum** of the second. These are positive
and $(A_j,B_j)$ misses the translated arm set by first difference.
Use superscripts $E,H$ to distinguish sides. Define
$$
 p=\lim_{n\to\infty}B^E_{13+4n}/A^E_{13+4n},\qquad
 q=\lim_{n\to\infty}B^H_{15+4n}/A^H_{15+4n}.
$$
We obtain $p=2.60618413577234\ldots$ and
$q=4.24020875656550\ldots$.

To see that these limits control **all** gaps, mark the endpoints of
every child hull along the minimizing path. Within each parent this
leaves the successive intervals from the end of the first child to
the start of the second, the full width of the second, and similarly
for any third child. Recursion continues inside the first child.
A forced digit adds no interval. The first-child hulls shrink to 0.
Every marked point is attained, so any gap is contained in one of
these intervals. It suffices to bound the right-to-left endpoint
ratios of this list.

For the actual prefix $w$ with bottom row $(c,d)$, put $r=c/d$.
If $x_0$ is the tail of the minimum, then for an endpoint tail $x$
the distance equals
$$
 \frac{1}{d^2(1+rx_0)}\frac{|x-x_0|}{1+rx}.
$$
For each phase $j=12,13,14,15$ the last five digits and parity repeat
after four greedy digits. This suffices for every remaining ban and
for the same endpoint tails. The shape $r=[w^{\rm rev}]$ converges
along the phase to the periodic fraction repeating the reverse of the
last four digits. The checker cancels the common prefactor, bounds the
tail values by 56 digits and the limiting shape by 14 periods with
free remainder in $[1/4,4/5]$. The one-digit boxes are disjoint,
this interval is invariant and every proper-prefix state admits a
next digit. Thus greedy minima and maxima exist.

The lists in the receipt give the maximum on each arm at precisely
the first interval of the stated phase. All other left ratios are
strictly below 2.506 in the limit. In particular for sufficiently
small gaps of $E$ a ratio exceeding 2.506 can occur only in the
indicated first interval. For consecutive points in $E$ bounding
such a gap the endpoints must be the actual $A_j,B_j$, since that
whole interval is empty and both ends are in $E$.

## 2. Upper bound for the sum

Take a small open gap $(a,b)$ in $E+H$, not necessarily maximal.
Let $x,y$ be the largest points of $E,H$ respectively at most $a$,
and $X,Y$ the first points above $a$. They exist by compactness,
the gap and the presence of 0 in each set. Both $x,y$ are positive
and $X,Y\ge b$. For any fixed $P>p,Q>q$ and sufficiently small $b$,
section 1 gives $X\le Px$, $Y\le Qy$. The right endpoints of arm
gaps also tend to zero since the arm minima are accumulation points.

If $x+y\le a$, then $b/a\le PQ/(P+Q)$. Otherwise $x+y\ge b$.
Translating the gap by $-y$ gives an empty interval of $E$, so
$b-y\le P(a-y)$. Similarly $b-x\le Q(a-x)$. Neither $x$ nor $y$
can equal $a$, by accumulation at zero. With $t=b/a$ this gives
$$
 t\le (x+y)/a\le (P-t)/(P-1)+(Q-t)/(Q-1).
$$
At $P=p,Q=q,t=R=pq/(p+q)$ the last expression is strictly less
than $R$, as verified by rational bounds. It decreases with $t$.
Taking limits proves $G(K)\le R-1$.

## 3. Sharpness from the two different periods

In the designated phases the prefixes are
$w_n=122111311131113111\,(3111)^n$ and
$v_k=11132131123132313231\,(3231)^k$.
The period matrices have determinant one and traces 13 and 38.
Their larger eigenvalues are
$\lambda=(13+\sqrt{165})/2$ and $\mu=19+6\sqrt{10}$.
The positive bottom-right entries after multiplication by the fixed
prefix matrices are asymptotic to positive constants times
$\lambda^n$ and $\mu^k$. Indeed the second eigenvalues are reciprocal
and the growing coefficients cannot vanish for increasing denominators.
Section 1 now gives
$$
 B^E_{13+4n}\sim c_E\lambda^{-2n},\quad
 B^H_{15+4k}\sim c_H\mu^{-2k},\quad c_E,c_H>0.
$$

The two log periods have irrational ratio. A common positive power
would be rational since the quadratic fields are distinct, whereas
conjugating the power in either field gives its reciprocal.
By density of the irrational rotation modulo $2\log\mu$, choose
$n,k\to\infty$ making the two $B$ values asymptotically equal.
Indeed one approximates $\log(c_E/c_H)$ by
$2n\log\lambda-2k\log\mu$ with errors tending to zero.

With these indices suppressed, the open interval
$(A^E+A^H,\min(B^E,B^H))$ misses $E+H$. A sum either uses only
the two first children or has at least one term reaching the next
child. Earlier departures are even larger. Its endpoint ratio tends
to $R>1$, hence the interval is eventually nonempty and maximal.
This proves sharpness.

## 4. A controlled change at every large left scale

At $w_n$ replace the next four minimizing digits `3111` by `3123`,
then append nine 2s and an arbitrary infinite binary tail.
Allow any original right arm. The left value decreases by some
$\delta_n>0$ from the **original left minimum**.
The same distance formula and limiting shape as in section 1 give,
uniformly in the binary tail, for all sufficiently large $n$,
$$
 0.050 < \delta_n/B^E_{13+4n}<0.052 .
$$
The checker uses the complete free-tail box after the new digits
and nine 2s, with strict inequalities at the limiting shape.
Continuity gives the assertion for large $n$.

Only the 3 immediately after $w_n$ requires a restart. Its inward
and outward prefixes are `11131113 / 123222222`. The last nine
digits of $w_n$ are independent of $n$, so the finite 17-ban check
at $n=0$ covers every crossing occurrence. No ban can reach a
binary tail past the nine 2s, since the maximum length is ten and
every ban contains 3. The new 3 is at distance at least 19 from
the mark. Its height is below 4.34 by direct free-tail comparison.
The two radius-8 windows about the two special positions are disjoint.
Every competitor satisfies the [local guards and padding proof](README.md#all-competitors-and-the-lagrange-realization).
The new marked values are at least $m-\delta_n>4.34$ for large $n$.
Take $K^+$ to include these values for all sufficiently large $n$.

In the aligned gaps of section 3, use the right point $B^H$.
The new displacement $B^H-\delta_n$ is eventually strictly between
the endpoints since after division by $B^E$ they approach $1/R$ and
1. The attainable displacements include a Cantor set, by continuity
and injectivity of the continued fraction map on infinite binary tails.

Finally take a gap of $K^+$ with $t=b/a\ge D=1.585$. Use section 2
with $P=2.607,Q=4.241$. Its second case is impossible at $D$.
In the first case
$$
 x/b\le 1/D-1/Q < 1/2.506,\qquad
 X/b\le P(1/D-1/Q)<1.031,\qquad
 Y/b\le Q(1/D-1/P)<1.049 .
$$
Since $X\ge b$, section 1 forces $X=B^E_{13+4n}$ for large $n$.
Now $Y-\delta_n$ belongs to $K^+-m$ and is strictly between
$(1-0.052\cdot1.031)b>a$ and $(1.049-0.050)b<b$.
This contradiction gives the claimed bound for **every** sufficiently
small gap. It leaves open whether any gaps of the full spectra occur.
