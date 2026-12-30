# A product calculation with four digits

Use $K=\{[0;e_1,e_2,\ldots]:1\le e_i\le4\}$ and $F_j(x)=1/(j+x)$.
Its endpoints are $m=(\sqrt2-1)/2,\ M=4m$, the fixed alternating
tails with first digit 4 and 1 respectively. This follows from the
order and contraction of continued-fraction cylinders. Put $L=M-m$.

## An interval of products

A piece is
$$
       A+F_w(K_{\ge i}),\quad
 K_{\ge i}=\bigcup_{j=i}^4 F_j(K),\qquad 1\le i\le3 ,
$$
including the empty word. Assume its values are positive and
$A+F_w$ is nonnegative on $[0,\infty]$ (extended endpoints).
Work in logarithms. A split at level $i$ separates digit $i$
from digits $i+1$ to 4, with a singleton digit absorbed into
the prefix. Consider the following four numbers **before**
the prefix and the logarithm, in increasing order.
$$
             m,\quad F_{i+1}(m),\quad F_i(M),\quad F_i(m).
$$
The outer intervals are the two child hulls and the inner one
is the gap. These three lengths are always measured **after**
applying the specified coordinate when testing a split.

Here are elementary estimates ensuring that future cuts work.
For any two disjoint positive intervals, the ratio of their
lengths after applying $\log(A+F_w)$ lies between the ratios
for $x$ and $-1/x$. In fact the absolute derivative is
$$
          \frac{c}{(p x+q)(r x+s)}
$$
with $c>0$ and nonnegative coefficients. Use the original
positive denominator of $F_w$ and the numerator of $A+F_w$,
whose two coefficients are nonnegative by the endpoint tests.
This density is decreasing and its product with $x^2$ is
increasing. Integrating the resulting pairwise comparisons
on the product of the two intervals proves the assertion.
The same reasoning applies after any further prefix.

In particular, at each split the following hold.

* Both child hulls have length at least that of the gap.
* A child which absorbs a digit and starts again with the full
  $K$ has length at most four times the gap. At a full node
  the two child lengths are at least $5/2$ and $3/2$ times
  the gap respectively in the original order. Thus its gap
  is at most $1/5$ of the full length.
* If the other child still has two or three possible first
  digits, its next gap is at most the previous one.

For the first two comparisons, divide each outside length by
the middle length. In the identity coordinate the pairs are
in the following rational boxes, obtained by substituting
$1.41421356<\sqrt2<1.41421357$ in the four endpoints.
In the inverse coordinate the right quotient is $L/(1-L)$
and the left one is $(4-i-1+L)/(1-L)$.

|$i$|Left|Right|
|---|---:|---:|
|1|$(2.62,2.63)$|$(2.99,3.01)$|
|2|$(2.50,2.52)$|$(2.38,2.39)$|
|3|$(1.30,1.31)$|$(2.15,2.16)$|

For the last comparison the gaps with indices $1,2,3$ have
lengths $(1-L)/((i+M)(i+1+m))$ in the identity coordinate
and all equal $1-L$ in the inverse one. This proves that
the next gap never increases in either child.

Now take any two pieces. If **the first gap on each side has
length at most the other hull length in logarithms**, their
product contains the entire product of hulls. At each step
split a side with largest current gap. Its two sums of log hulls
cover the old sum by the assumed comparison. The two children
are long enough for the opposite gap, and their next gaps
cannot increase. For any desired log sum follow a containing
child. Neither side can stay fixed forever since infinitely
many splits on the other force its length to zero while the
fixed gap is positive. Both nested digit chains therefore
converge to points of the indicated sets with the desired sum.
This argument applies only to the indicated four-digit pieces.

## The finite range of products

For phases $\theta,\psi$ and $3/4\le P\le4$, seek positive
$x,z,y,w$ with $xz=yw=P$. Use $\theta$ on the $x$ side
and $\psi$ on the $z$ side, and use the negative phases on
$y,w$. To specify any one of these variables let $\alpha$
be the phase taken in $[0,1]$. Put
$$
   \phi=\alpha-j,\quad j=0\ (\alpha\le1/2)
                          \text{ or }1\ (\alpha\ge1/2).
$$
Use opposite choices on the two sides of the same color, so
$\phi$ changes sign. In particular use the representatives 0
and 1 together. We claim there is a product representation
for each pair independently, with each variable having the form
$$
             k+\phi+u,\quad u\in K,\quad 0\le k\le2
                    \text{ an integer}.                     \tag{9}
$$
For $k=0$ impose an additional condition. If $j=0$, the first
digit of $u$ is at most 3, and if $j=1$ it equals 1.

[small.py](small.py) checks this as follows. Treat the whole
phase square including both choices at half, using closed bins
on either side. By exchange symmetry it suffices to cover the
lower triangle, keeping the entire box at diagonal bins.
For each variable try the pieces above with prefix length at
most two, $A=\alpha+k-j$. For $k=0$ enforce the digit condition
already in the prefix. Discard a piece if it fails the endpoint
test on $[0,\infty]$. For a closed phase bin $[u,v]$, shift
the lower hull end by the largest allowed shift and the upper
one by the smallest. For a pair this gives a product interval
lying in all the individual products of hulls.

The logarithm comparisons use ratios in the positive coordinate.
For two ordered positive ends the ratio of larger to smaller
decreases under common positive translation. Bound the gap
ratio above at the smallest shift, and the hull ratio below
at the largest. These use outward rounding of the appropriate
endpoints on the grid $10^{-14}\mathbb Z$. All operations are
integer operations starting from an integer square root and
reciprocal bounds in reversed order. A move requires both strict
comparisons of ratios and extends the current product frontier
by strict overlap. Bisect both bins on failure.

The final check uses 246 phase boxes and 1,029 pairs of pieces,
with no unresolved bins. The side counts by reciprocal width
$8,16,32,64$ are $1,95,134,16$. The infinite argument above
therefore proves (9) over the full range, independently for
positive and negative phases.

### Second calculation

[boxes.txt](boxes.txt) was proposed separately by a floating
point search. Each row lists the reciprocal width, the two
zero-based bin indices and then pairs of arms in frontier order.
The first character of an arm encodes the integer shift $k-j$
plus one, its last character is $i$ in $K_{\ge i}$ and the
intervening digits give the prefix in reading order.
[surd.py](surd.py) uses the exact ordered field $\mathbb Q(\sqrt2)$
with no rounding. It checks the initial split estimates, forms
the integer prefix matrices and tests both numerator coefficients
at the worst shift, then verifies both comparisons, the start,
the strict overlaps and the end in each row. Marking both orders
of the bins covers the 4,096 closed squares of side $1/64$.
Both halves at phase $1/2$ are tested with their own restrictions.
