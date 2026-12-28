# The two one-sided minima for $31\,2^r$

Take odd $r\ge3$, $n=r+2$, $a=1\,2^r$ and $\bar a$ its reversal.
For a digit $j$ put $F_j(t)=1/(j+t)$ and compose in written
order. At the 3 the left and right fractional tails are
$$
 x=[0;\overline{\bar a3}],\qquad z=[0;\overline{a3}],\qquad b=3+x+z .
$$
All other sites have height below 4. Denote by $\tau$ the primitive
trace, $\Lambda=(\tau+\sqrt{\tau^2+4})/2$ the larger eigenvalue,
$\theta=\Lambda^{-2}$ and $g(v)=v/(1-v)$.

## The periodic data

Let $\ell=1+\sqrt2$ and $p_j=(\ell^j-(-1/\ell)^j)/(2\sqrt2)$.
The matrix for $F_{2^r}$ has rows $(p_{r-1},p_r)$ and
$(p_r,p_{r+1})$. Multiplying on the left and right by the digit
matrices for 1 and 3 gives
$$
 \tau=p_{r+3},\quad q=p_r+p_{r+1},\quad
 b=\sqrt{\tau^2+4}/q,\quad z-x=p_r/q .
$$
Indeed $q$ is the lower left entry of the fractional map for
$a3$. Its two fixed points are $z,-3-x$, by reversing the digits
for the negative root, or by the quadratic equation. Their sum
and difference give the two identities. For $\bar a3$ the roots
are $x,-3-z$. These matrices and the ordinary period matrix
have the same trace.

Put $y=\ell^{-2(r+1)}$, $c=\ell^2/\sqrt2=2+3/\sqrt2$ and
$d=\ell^{-2}/\sqrt2$. Then $q=(1+y)/(2\sqrt y)$,
$\tau=(c-dy)/(2\sqrt y)$, so
$$
        c^2-b^2=\frac{(2+12\sqrt2)y+12\sqrt2\,y^2}{(1+y)^2}.
$$
Here $0<y<.001$, the right side increases with $y$, and
$2y<c-b<3y$. Also $z-x=(\ell^{-1}+\ell y)/(\sqrt2(1+y))$
lies between $1-1/\sqrt2$ and $5/17$. In particular
$$
 4.1193<b<c<4.12133,\quad .412<x<.415,\quad .705<z<.709,\quad
 0<\theta<\min(1/4900,y/4).
$$
For the first inequalities use $\tau=70,q=17$ at $r=3$.

## Exterior choices

For the minimizations we may work up to height 4.1255, since
the candidates lie strictly below it. Thus we have ternary
digits. Use
$$
 X=[0;\overline{113231}],\qquad Y=[0;\overline{3313}],
 \qquad Z=F_{33121}(Y).
$$
By the [first-difference and padding tests](../2026-12-28-crossings/separators.md)
the following choices work.

* After a 2, a tail beginning with 1 is at least $X$.
  The latter may be inserted with all new heights below 4.082.
* A tail beginning with 3 is at most $Y$, which may be inserted
  with the same bound for any past.
* The extra option $Z$ may be inserted after `22`, again below
  4.082. Any allowed tail $V'$ beginning with 3 and less than
  $Z$ satisfies
  $$
                      V'\le V=6610/21601.
  $$
  In fact a tail beginning `331213` is at least $Z$ by the
  preceding upper bound on the last 3 tail and the odd length
  of `33121`. Among the other six-digit cylinders below this one
  the largest upper bound is from `331212` with free exterior
  in $[.263,.792]$.

The [rational replay](constants.py) checks the third choice as well
as the first two. The safe endings are `1132` and `3` for the two
terminal periods followed by all 2s, after at least 16 copies.
For the extra word use the ending for $Y$.

Define
$$
 P_X=-F_{23}^{-1}(X),\qquad P_U=-F_{213}^{-1}(U)
                      \quad (U=Y,Z,V),
$$
and write
$$
 A=1+\frac{b}{P_X-3-x},\quad B=1+\frac{b}{P_Y-3-z},\quad
 D=1+\frac{b}{P_Z-3-z},\quad D'=1+\frac{b}{P_V-3-z}.
$$
We will use
$$
             2<B<D<A<2.04,\qquad D'>A+.00003.            \tag{1}
$$
Indeed $P_V<P_X+z-x<P_Z<P_Y$, using
$.29289<z-x<.29412$ and the [checked constants](constants.txt).
The leftmost difference exceeds .00013 and the product of
denominators in $D'-A$ is below 17.

## Cross ratios and the first mismatch

For $f=F_{a3}$ the coordinate $(v-z)/(v+3+x)$ conjugates $f$
to multiplication by $-\theta$. This follows from the two fixed
points and derivative at $z$, with determinant $-1$.
Reversal gives the coordinate $(v-x)/(v+3+z)$ for $F_{\bar a3}$.
In either case a coordinate $s$ means the arm has changed from
its periodic value by $b\,g(s)$.

From a peak 3 look outwards on either side. Suppose the first
mismatch comes within the next $n$ digits and the altered arm
is **smaller**. On the right the latest possible mismatch is
at distance $n-1$, changing 2 to 1. Indeed at distance $n$,
an odd position, a decrease would require a digit greater
than 3. On the left the latest possible distance is $n-2$,
changing 2 to 3, since the digit at distance $n-1$ is already
1. Any earlier first difference giving a decrease gives a
strictly smaller arm than every such latest change. This is
just the alternating order on digit sequences.

The largest decreased right arm therefore uses $X$ at that
last opportunity. The resulting arm is $F_{a3}(-P_X)$, by
cancelling its final maps $F_{23}$. The corresponding left
arm uses $Y$ and equals $F_{\bar a3}(-P_Y)$. These are
identities of fractional-linear maps. The exteriors after
cancellation are the actual continued fractions. Before
applying the period map, the coordinates of $-P_X,-P_Y$ are
$A,B$. Hence the arm changes at the nearest 3 are
$b\,g(-A\theta),b\,g(-B\theta)$.

## Exact costs

In an infinite periodic past, a departure alternately lowers
and raises the heights at successive old 3s back from the cut.
If it lowers the nearest one, the next rises by at least
$b\,g(A\theta^2)$ for a right departure, by the order comparison
and multiplication by $-\theta$. A departure to the left gives
the bound with $B$.

To see that raising the nearest 3 cannot improve the answer,
any mismatch within one period changes the arm by at least
$1/(80\tau^2)$. First-digit images have separation $>1/20$,
the common prefix has continuant at most $\tau$ by completion
to a rotation, and its derivative magnitude is at least
$1/(4\tau^2)$. In absolute value its cross ratio change from
zero is therefore greater than $\theta/400$ since the denominator
is below 5. A positive change of this size costs more than
$5b\theta^2$, whereas even the sum of the two proposed excesses
is smaller than that.

With the indicated exteriors the two bounds are attained. Earlier
positive changes are smaller by the cross ratio formula, the
nearer peak is lowered, and new sites are safe. Uniqueness
follows from strict order at every first difference. We obtain
$$
           E_r=\frac{b}{1-B\theta^2},\qquad
           R_r=\frac{b}{1-A\theta^2}.                       \tag{2}
$$
All the candidates used here and in [the finite match proof](finite.md)
are at most $b+5b\theta^2<4.1255$. This is also less than
$b_{r+2}$, since $5b\theta^2<2y^2$ and the next $y$ is
$y/\ell^4<y/30$.

Let $A_\infty,B_\infty$ be the limiting expressions, using
$b=c,x=\sqrt2-1,z=1/\sqrt2$. Since $\Lambda\sim c/(2\sqrt y)$,
$$
 \lim_{r\to\infty}\frac{(E_r-b_r,R_r-b_r)}{(c-b_r)^2}
  =\frac{64(B_\infty,A_\infty)}{c(2+12\sqrt2)^2}.
$$
As $T=\Lambda^2+\Lambda^{-2}$, multiplying the two excesses
by $T^2$ gives limits $cB_\infty,cA_\infty$, respectively.
