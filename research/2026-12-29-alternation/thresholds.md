# A site with height in a gap

Let $G$ be the union of the [four largest gaps above 4.1](../2026-12-28-largest/README.md),
with the same rank numbers. This argument uses the gap endpoints and
the full finite arithmetic in [checks.json](checks.json). Write $(a,b)$
for gap 3. A **visit** means that one specified Perron height belongs
to $G$. The maximum of the sequence need not be there.

Write $H=\sup h_i$ on bilateral sequences of positive integers and
use $F_w$ for composition of the maps $F_d(z)=1/(d+z)$ in reading
order. Pairs $(x,y)$ denote fractional tails read out from a site
in opposite directions. We study two tests.

* The actual test at ceiling $c$ requires $H\le c$ and
  $s=e+x+y\in G$ at the site with digit $e$. All relevant ceilings
  in the comparison of minima can be taken above the rightmost gap endpoint.
* The independent test requires $x,y\in K_c$ and
  $s=e+x+y\in G$ for an integer $e$. Use the complement $K_c$
  of the open [one-arm holes](../2026-12-29-rational-holes/README.md)
  with no denominator limit, in $[0,1)$. These sets increase with $c$.
  Allowing different upper bounds on the two arms with maximum $c$
  gives the same feasibility test.

In the second case we may increase the ceiling to a specified test
value. In either case $e=3$ or $4$ since $0<x,y<1$ and $s\in G$.
In a range where the actual test allows a given visit, the actual
height at another site may exceed $s$. One cannot replace one test
by the other.

## 1. A common finite reduction

Use $4.5210389=L_0\le c\le D_0=4.5221$. For the independent
test it suffices to consider $c$ above all four gaps. For $x$
read its digits with initial inward value $1/(d-x)$. In the
actual test $d=s$ and in the independent one $d=c$.
In both cases all heights on that arm are at most the prescribed
ceiling. For the independent test this is also sufficient on
that arm. Indeed apply the [cut identity](../2026-12-28-forms/criterion.md)
with roots $x,x-c$ to each convergent $p/q$, starting with $0/1$.
Its absolute form value is
$$
 q^2 |x-p/q| (c-x+p/q).
$$
For $|x-p/q|\le1$ the test that this is at least one is precisely
the corresponding exclusion from the open hole. Conversely every
hole hit is at a convergent by the strict $1/(2q^2)$ bound, including
integer translates at the ends. A rational $x$ is forbidden.
No test on the opposite fractional tail was used.

Every digit is at most 4. The initial inward value and every
infinite outward tail belong to $J=[1/5,5/6]$. The digit maps
preserve $J$. Each arm avoids the same 17 factors of
[scope.py](scope.py), since the largest of the per-site lower
bounds using arbitrary external values in $J$ is always at least
$21367/4725>D_0$. For extrema in this relaxation, track the
longest suffix which is a proper prefix of a ban, delete vertices
with no infinite continuation and use the first differing digit.
This gives a greedy extreme whose digits repeat as soon as both
state and parity recur.

For every pair of prefixes $u,v$ discard the pair if their
intervals using $J$ miss the gap after translation by $e$,
or if either is dead. Test each prefix separately for a site
forced above $D_0$. On $u$, if $x\in[l,h]=F_u(J)$,
the initial inward value lies in
$$
 [1/(D_0-l),1/(L_0-h)].
$$
Use the endpoint giving the lower bound after reading the digits
before that site, and minimize the remaining fractional tail using
$J$. Finally discard a pair when both greedy minima sum, after
translation, to at least the upper endpoint, or both maxima to
at most the lower. Strict comparisons use rational enclosures,
and equality uses identity of the two eventually periodic tails
with the listed gap endpoint, allowing reflection.

Extending both prefixes one letter at a time and identifying a
pair with its swap leaves no pairs by length 8 in ranks 1, 2 and 4.
In rank 3 exactly two pairs remain at length 14. Both have $e=3$ and
after choosing the order,
$$
 x:\ 12132131312132,\qquad y:\ 1312313121313\,j,\quad j=1,2.
 \tag{1}
$$
This test used the wider bounds even for the smaller ceilings.

## 2. The periodic word and the two extremal tails

Let $[u;v]$ here denote the fractional continued fraction with
head $u$ and periodically repeated $v$, omitting an empty head.
Define
$$
\begin{array}{lll}
 U=121321313,& X=[\,;U],& f=F_U,\\
 V=131231213,& Y=[\,;V],& g=F_V,\\
 A=[12132131312133313;121313111313],\\
 B=[13123131;213131113131],\\
 Z=[1312313121313113;131213131113].
\end{array}
$$
Thus $b=3+A+B$. The digit matrices of $U,V$ are
$(169,640;230,871)$ and $(181,676;230,859)$ in row order.
Put
$$
 P=3+X+Y=\sqrt{270401}/115,\quad
 S=3+A+Y,\quad D=A-X,\quad E=4.5217474919 .
$$
The periodic sequence with the arm $X$ outward from a 3 and $Y$
on the opposite side has height maximum $P$. This follows from
the nine upper right entries of the rotated matrices and
[the periodic calculation](../2026-12-28-largest/short.md).
In particular $X\in K_P$. The site at distance $9k$ on the first
arm after $k$ copies of $U$ has digit 3, and if $x=f^k(u)$ its
height is
$$
                     3+u+g^k(v).                              \tag{2}
$$
Here $v=y$ for the actual test and $v=c-3-x$ for the independent
one. Indeed the eight intervening digits in reverse order followed
by 3 give $V$. Formula (2) does not use any digits beyond the cut
in the formal inward direction.

The following estimates are checked by [levels.py](levels.py).
$$
 \begin{gathered}
 1.79\cdot10^{-10}<D<1.80\cdot10^{-10},\quad
 E-P<2.7\cdot10^{-10},\\
 1.58\cdot10^{-5}<Y-Z<Y-B<1.59\cdot10^{-5},\\
 a<4.52173166<3+X+B-10^{-15}<3+X+Z+10^{-15}<b<P .
 \end{gathered}
$$
The prefix of $x$ in (1) gives $X-10^{-9}<x<X+10^{-10}$.
Greedy minimization after the first 13 digits of $y$ gives $y\ge B$.
For $x\ge X-10^{-15}$ one has $y\le Z$. Indeed the greedy maximum
after the head of $Z$ gives $Z$. For each earlier first difference
in the increasing direction, even the greedy minimum gives
$3+X-10^{-15}+y>b$.

Another first-difference test on the same graph will be used repeatedly.

> If $u>X$ and its first 18 digits do not agree with $UU$,
> then the first difference is within the first 14 digits and
> $u\ge A$.

In fact one can start from the unrestricted state on any suffix,
retain each possible first difference giving the larger value,
and minimize afterwards. The least result is $A$, at digit 14.
For words agreeing on 14 digits this also follows at the last
four digits from the ban on `14` and the parity rule.

## 3. Leaving the period

Use $c\le E$, and for the independent test first consider $P\le c\le E$.
In the actual test $y<Y$, since $s<b$ and (1) holds.
If $x<X$, then $x=f(u)$ with $u>X$. Equation (2) and the fact
that $g$ is decreasing give $u-X\le E-P$ for the actual test,
hence
$$
                0<X-x\le (E-P)/871^2<10^{-15}.              \tag{3}
$$
Consequently $B\le y\le Z$ for **all** actual visits in this range.

Suppose $x\ne X$. If $x>X$ start at $k=0$. If $x<X$ first
consume one $U$ and start at $k=1$. While the remaining fraction
$u>X$ starts with $UU$, remove them and increase $k$ by two.
Strict increase under $f^2$ keeps the new value above $X$.
The process terminates because $x\ne X$. In the even case (1)
and the first-difference test require at least two copies.
Thus for a unique index $n\ge1$,
$$
                  x=f^n(u),\qquad u\ge A,
$$
where the first 18 digits of $u$ differ from $UU$. We call $n$
the index of departure. This definition applies also in the
independent test. In particular $f^n(A)$ itself has index $n$.

For the actual test, the sharp minimum of $H$ at index $n$ is
$$
 R_n=3+A+g^n(y_n),\qquad
 y_n=\begin{cases}
      B & n\text{ even},\\ Z& n\text{ odd}.
     \end{cases}                                               \tag{4}
$$
The lower bound follows from (2) since $g$ is decreasing. Equality
forces $(x,y)=(f^n(A),y_n)$ up to swapping. For $x=X$ the sharp
minimum is
$$
                         C=3+X+g(Z),                           \tag{5}
$$
with equality only for $y=Z$. This uses (2) at $k=1$.
All these bounds are attained as shown below. The sequence $R_{2j}$
increases to $S$, and $R_{2j-1}$ decreases to $S$, because $g^2$
is increasing and strictly contracts toward $Y$. The minimum
in (4) is $R=R_2$. In particular $P<C<R<S<R_1<E$.
For either parity the difference $|R_n-S|$ is comparable to
$(520+\sqrt{270401})^{-2n}$ by diagonalizing the matrix of $V$,
or by the exact cross-ratio formula at its two fixed points.

## 4. Attainment and the other sites

For (4) use the stated equality arms. For (5) take $X,Z$.
The central value belongs to $(a,b)$ because $|f^n(A)-X|\le
D/871^2<10^{-15}$ for every $n\ge1$. Every intermediate height
at $9j$ with $0<j<n$ is at most
$$
 P+D/871^2+(Y-B)/859^2 < P+2.2\cdot10^{-11}+10^{-15}<R.
$$
For the periodic arm in (5), use $3+X+g^j(Z)$ at every such
multiple. The largest is (5) itself.

For all other noncentral sites [the finite test](levels.py#L122)
uses radius 16 and $J$ at the unknown ends. Test $X$ and
$f^n(A)$ for $1\le n\le5$ against each of $B,Z$.
Include the whole window until the start of the eventual period,
and then one entire phase cycle of windows contained in that period.
All 1,216 tested upper bounds are below 4.5217. For $n>5$ a
window of 33 digits cannot meet both ends outside the repeated
block $U^n$. A window touching just one exterior also occurs for
$n=5$ with the same offset from that end. Windows inside the
block occur in all phases already since $45-32\ge9$.
The omitted positions at the multiples of 9 respect these shifts.
This proves the uniform bound.

For every $n\ge1$ the two ends can be cut after any sufficiently
large number of whole periods and extended by 2s. All new windows
through a join are bounded by the three checks for $A,B,Z$,
each strictly below 4.5217. Away from the joins the retained
finite central sites converge to the original heights. The
same construction can be made on the $Z$ side alone in (5).
The periodic $X$ side in that formula has **not** been cut.
For (4) repeat padded cores with the lengths on both sides and
the separating runs of 2 tending to infinity. This makes $R_n$
a Lagrange value with the prescribed central value as another
forward accumulation height. It also approximates $R_n$ by
periodic examples containing a visit.
