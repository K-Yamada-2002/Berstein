# Opposite endpoints and the field of a contact

For each of the languages cp35 and nine let $K$ be the continued fraction
set of the all-twos state. We can even use **different** languages on
the two sides. An endpoint here is the maximum or minimum of a nonempty
cylinder of $K$. Equivalently there is an open interval on its right
or left, respectively, missing $K$. Indeed choose a cylinder of
smaller diameter than that interval. The cylinders are relatively open
and closed, with disjoint siblings, and there are no isolated points.

Use $F_d(x)=1/(d+x)$, $F_{uv}=F_u\circ F_v$. Label the two following
periods by $A,B$, coded as 0 and 1 in [the check](faces.py).
$$
 \begin{array}{c|cc}
 T&A&B\\\hline
 P_T&231113&1333\\
 H_T=[0;\overline{P_T}]&(-8+2\sqrt{26})/5&(-33+\sqrt{2805})/26\\
 k_T&\mathbb Q(\sqrt{26})&\mathbb Q(\sqrt{2805})
 \end{array}
$$
Every endpoint is $x=F_w H_T$ for some finite word $w$, with $w$
even in length at a maximum and odd at a minimum. We use the
[greedy verification](../2026-12-30-unique/anchors.py) on all states
and both orientations. In each period we begin at the maximizing state.
Remove all copies of $P_T$ at the end of $w$. This preserves parity
and the value, but the state at the end of $w$ can change. Each such
point generates $k_T$, since the fractional linear prefix is invertible
over $\mathbb Q$. Write $X$ for its quadratic conjugate and
$D_x=x-X$.

## The only exceptions to the conjugate order

For a minimum $D_x>0$. For a maximum $D_x<0$ except at the
four maxima in the first block below. The second block lists all
minima with $|X|>1$. The last row gives the most negative $D_x$
at a maximum. All these words work in both languages.
Here $\epsilon$ is the empty word.

|$T$|shortened $w$|$(x+X)/2$|$D_x$|
|---|---|---:|---:|
|$A$|$\epsilon$|$-8/5$|$4\sqrt{26}/5$|
|$A$|`1113`|$-7/5$|$4\sqrt{26}/5$|
|$B$|$\epsilon$|$-33/26$|$\sqrt{2805}/13$|
|$B$|`33`|$-45/26$|$\sqrt{2805}/13$|
|$A$|`3`|$-7/11$|$4\sqrt{26}/11$|
|$A$|`113`|$-4/11$|$4\sqrt{26}/11$|
|$A$|`31113`|$-1$|$\sqrt{26}/2$|
|$B$|`333`|$-1/2$|$\sqrt{2805}/33$|
|$B$|`12`|$5/2$|$-\sqrt{2805}/15$|

The table entries follow by applying $F_w$ to the two roots.
Here is the finite reduction establishing completeness.

1. For each $T$, start with its designated state (34 and 90 for cp35,
   7 and 14 for nine). Close backwards by the **whole** period.
   The resulting states are exactly those from which some number of
   copies of $P_T$ lead to the designated state. Thus any word from
   the root ending in this set gives an actual endpoint, by using
   those copies before greedy continuation.
2. Starting with these states, extend the suffix backwards by one
   symbol at a time, keeping the full preimage of the state set.
   Skip words ending in $P_T$ when testing values. At length seven
   test from **all possible starting states**. For the matrix
   $\left(\begin{smallmatrix}a&b\\c&d\end{smallmatrix}\right)$ of
   each remaining suffix $s$, with $L=\overline{H_T}$, check
   $$
                     cL+d<0,\qquad 0<F_s(L)<1.
   $$
   The determinant $(-1)^7$ gives $D_{F_s H_T}>0$. Prepending
   any digit flips this sign and keeps both values in $(0,1)$.
   A shortened word of length at least seven has such a suffix.
3. At lengths zero to six test every shortened word with the root
   in its preimage. There are 20 values with $|X|>1$ in each
   language. The four exceptional maxima have $X<-33/10$.
   Except for the last row in the table, the remaining maxima have
   $-3<D_x<0$. For $|X|<1$ the absolute difference is less than
   $9/5$, since $1/4<x<4/5$. The rational bounds are strict, with
   outward rounding on a grid of step $10^{-80}$.

|language|period|states in step 1|short words in step 3|suffixes in step 2|
|---|---|---:|---:|---:|
|cp35|$A$|89|710|1407|
|cp35|$B$|83|606|1208|
|nine|$A$|14|709|1396|
|nine|$B$|12|604|1186|

We use the root condition in step 3. For example $F_{13}H_A$
at another state need not obey the claimed rule for maxima.

## A projectivity and its conjugate constraints

Take the [trace chart](../2026-12-30-centers/centers.md)
$$
 g_z(x)=\frac{(1+t)x+u}{1-t+vx},\quad z=(t,u,v),\quad
 \|z\|^2=2t^2+u^2+v^2<1/4 .
$$
Let $x,y$ be endpoints of opposite orientations with $g_z(x)=y$.
Use $g_{-z}$, the inverse, if necessary to make $x$ a maximum.
Let $F$ be **any** real field containing $t,u,v$. Either $x,y$
both belong to $F$, or both are outside $F$. In the latter case
$F(x)=F(y)$ is quadratic over $F$, and conjugation over $F$
requires
$$
                             g_z(X)=Y.                     \tag{1}
$$
The denominators are nonzero since the matrix is invertible.

Suppose first that $|X|<1$ or $|Y|<1$. In the former case $g_z$
has positive denominators at $x,X$ and preserves their order.
In the latter case $g_{-z}$ preserves the order at $y,Y$.
The determinant is positive, and $|t|+|v|\le\sqrt{3/2}\|z\|$.
Hence (1) and $D_y>0$ require an exceptional $x$, so $X<-33/10$
and $|Y|<1$. But (1) gives
$$
           |Y-X|\le\|z\|\sqrt{(X+Y)^2/2+1+X^2Y^2}.
$$
Writing $a=|X|>33/10$, the left side is at least $a-1$ and the
square root at most $\sqrt{(a+1)^2/2+1+a^2}$. This is impossible
since $5a^2-18a+5>0$. Equality $|X|=1$ or $|Y|=1$ is excluded by
irrationality.

Thus we have just $16\cdot4$ pairs to test. For each take
$$
 N=\begin{pmatrix}x+y&1&-xy\\X+Y&1&-XY\end{pmatrix},
 \quad b=\binom{y-x}{Y-X},\quad W=\operatorname{diag}(2,1,1).
$$
The simultaneous equations are $Nz=b$. With $G=NW^{-1}N^\top$,
the check proves $\det G>0$. The unique closest solution and
its squared norm are
$$
                   z_*=W^{-1}N^\top G^{-1}b,\qquad
                   d^2=b^\top G^{-1}b .                  \tag{2}
$$
This follows by orthogonality to $\ker N$ for the metric $W$.
For the 12 nonexceptional maxima the distance exceeds $1/2$
for each of the four minima. For **every** pairing of the four
exceptional maxima with the four minima in the table it is less
than $1/2$. This proves the 16-line assertion, before adjoining
inverse maps. Both lists of four are the same for the two graphs, so testing
the maxima of each graph against these minima includes the mixed case.

## The lines are disjoint in the entire open chart

Let $p=(x+X)/2,\ q=(y+Y)/2,\ r=x-X,\ s=y-Y$ in one of
these 16 cases. Now $r,s>0$. Solving the same equations gives
$$
       (t,u)=(a,b)+v(c,d),\quad a=\frac{s-r}{s+r},\
       b=q-p-(p+q)a,\quad c=\frac{rq+sp}{r+s},\
       d=pq+rs/4-(p+q)c .
$$
Include the inverses by negating $(a,b)$, leaving $(c,d)$ unchanged.
For two lines, a common point would require
$(A,B)=v(M,N)$ with the difference of the constant vectors
equal to $v$ times the opposite difference of the slope vectors.
For the 496 unordered pairs [the check](faces.py) uses one of
three strict tests.

* $AN-BM$ excludes zero.
* The first coordinate alone excludes $|v|<1/2$ by
  $|A|>|M|/2$.
* $M^2+N^2>0$ and substitution of the only possible
  $v=(AM+BN)/(M^2+N^2)$ gives norm greater than $1/2$.

Hence **at most one** opposed pair can have coordinates outside
the field of the map. In fact, at most one opposed pair satisfies
(1), regardless of how large that field is.

## The first two distances

By (2) and the [enclosures](lines.json), the first two
distances, ignoring the inverse copy, in strictly increasing order
are
$$
\begin{array}{c|cc|l}
 &x&y&d\\\hline
 d_1 &F_{33}H_B & F_{31113}H_A & .15766029897310656815515059006812\ldots\\
 d_2 &H_A & F_{31113}H_A & .20579830217101060485438186626631\ldots
\end{array}
$$
All others exceed $.3$. Equation (2), with the indicated $x,y$,
is an exact expression for $d_1$. The minimizing coordinates
belong to $k_A k_B$. Changing the signs of both radicals
interchanges the two equations and fixes (2), so they are in
$\mathbb Q(\sqrt{72930})$. They cannot all be rational, since
$x,y$ generate different quadratic fields. Neither endpoint is
in this third quadratic field. Thus $d_1$ is the **attained**
minimum norm of a map with an opposed pair outside its coefficient
field. For a rational map only pairs of the same type can occur.
For the second pair the line is $t=(-3-16v)/13,\ u=v$, giving
$$
              z_*=\frac{1}{425}(-39,-48,-48),\qquad d_2=\sqrt{18/425}.
$$
So $d_2$ is the **attained** minimum for rational maps with an
opposed pair. These sharp minima are for incidence alone.
Extra intersections could keep the map away from the closure of
every displacement component.
