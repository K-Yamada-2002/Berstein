# A ball for the first 28 cylinders

Use [the same chart as for opposite contacts](../2026-12-30-duality/planes.md).
Here $K$ is the tail set at the all-2 state for either graph in
[the computations](experiments.md). For $q\ge2$, stop at the first
prefix with continuant at least $q$. Let $K[q]$ be the union of
the **true closed convex hulls** of these cylinders. Set
$$
 g_z(x)=\frac{(1+t)x+u}{1-t+v x},\quad
 \|z\|^2=2t^2+u^2+v^2,\qquad
 D_z(x,y)=x-y+(x+y)t+u-xyv ,
$$
where $z=(t,u,v)$. Only $\|z\|\le3/20$ is needed. The denominator
and determinant are positive on the domain, and $D$ is strictly
increasing in $x$ and strictly decreasing in $y$. Write
$n(x,y)=(x+y,1,-xy)$, and call $z$ a displacement of $E$ when
$g_z E\cap E=\varnothing$. Let $R(E)$ be the infimum of the norms
of its displacements, taking $+\infty$ if necessary and working
in the trace chart on $\|z\|<1/2$.

## The vertex

The following are three pairs of stopping words for $q=6$.
For sign $b=+1$ choose the minimum of the first cylinder and
maximum of the second. Reverse both choices for $b=-1$.

|$i$|first|second|$b_i$|
|---:|---|---|---:|
|1|311|23|+1|
|2|221|11113|−1|
|3|113|132|+1|

Write $x_i,y_i$ for the six endpoints. [The check](corner.py)
reads digits greedily with alternating extremal direction. At a
fixed state the digit ranges are strictly ordered on $[1/4,4/5]$,
and the path is infinite. Upon repeating a state and a direction
we use the positive fixed point of the repeating word. Its matrix
in the convention $F_d(x)=1/(d+x)$ has determinant 1 and trace 102.
This gives all six numbers in $\mathbb Q(\sqrt{26})$.

Let $B$ have rows $b_i n(x_i,y_i)$ and define $z_*$ by
$$
                  D_{z_*}(x_i,y_i)=0,\qquad 1\le i\le 3 .
$$
Both graphs give the same endpoints and matrix. [Exact field
arithmetic](field.py) gives a unique solution, and
$$
 B^\top c=(2t_*,u_*,v_*)^\top,\qquad
       c_i>3/5,\qquad R_*^2=\|z_*\|^2
 =\frac{146714331702230749786}{15880795298470118025}
 -\frac{3189271019248859904}{1764532810941124225}\sqrt{26}.
$$
The norm $R_*$ starts with $.14949905346726482971908245$.
For all the remaining $28^2-3$ pairs of hulls, $D_{z_*}$ has
constant strict sign and absolute value $>69\cdot10^{-6}$.
There are 611 positive signs and 170 negative ones. The test uses
the two extreme corners of each product of enclosing intervals.
See [the numbers](corner.json), with $[a,b]$ denoting $a+b\sqrt{26}$.

It follows at once that all sufficiently small $d$ with $Bd>0$
give displacements $z_*+d$ of $K[6]$. Any such vector satisfies
$$
           \|z_*+d\|^2=R_*^2+2c^\top Bd+\|d\|^2> R_*^2.          \tag{1}
$$

## Exclusion of all other directions

We claim every displacement of $K[6]$ of norm at most $3/20$
satisfies $B(z-z_*)>0$, possibly after replacing $z$ by $-z$.
Inversion acts by $-z$, so impose $w=u+t-v/4\ge0$. For fixed
$t,v$ the contact equation reads
$$
  w=L(x,y)=y-x+(1-x-y)t+(xy-1/4)v .
$$
For a pair of closed intervals $[a,b],[c,d]$ the full interval
$[L(b,c),L(a,d)]$ gives contact. We can use smaller closed
intervals within the actual hulls. For their construction the
[simultaneous endpoint enclosures](../2026-12-30-duality/images.py)
give absolute error $<2/Q$, $Q=2^{55}$. Indeed the final two
enclosures per vertex have widths $<1024\cdot2^{-100}$, prefix
maps have derivative at most 1 in absolute value, and the image
is rounded down to a multiple of $1/Q$. Shrink by $2/Q$ at
each end for this covering calculation.

On a square in $t,v$ with center $(T,V)$ and half side $r$ take
the maximum of the lower end $L(b,c)$ and the minimum of the upper
end $L(a,d)$ over the square, using the sum of absolute slopes
times $r$. Denote these two bounds for pair $j$ by $l_j,h_j$.
For a displacement all ordinary intervals $[l_j,h_j]$ must be
avoided. There is a useful additional interval
$$
                         [\max(l_1,l_3), h_2].                \tag{2}
$$
A displacement here has missed the full true interval for each of
the three pairs. Since it is at or above the smaller-interval
lower end for 1 and 3, it must be strictly above the true upper
ends for both. For 2 it must be strictly below the true lower
end. These are exactly $B(z-z_*)>0$. This deduction uses the
intervals at the actual $t,v$ even if their intersections over
the entire square happen to be empty.

[The integer check](sphere.py) starts at the square $[-1/4,1/4]^2$.
The upper bound on $u^2$ is
$$
  e=(3/20)^2-2\max(0,|T|-r)^2-\max(0,|V|-r)^2.
$$
It skips a square if $e<0$. Beginning at $w=0$, merge the ordinary
intervals and (2), ignoring inversions, until at the covered end $w$
we have $w-(T+r)+(V-r)/4>\sqrt e$. The same strict test at zero
can already make the square empty. Failure causes subdivision into
four equal squares. For $S=2^{25}$, $t,v,r$ use units $1/S$ and
$w$ uses $1/(SQ^2)$. The last comparison uses squares and a sign
check. [Both traversals](sphere.json) finish by depth 14, with
4,937 and 5,369 nodes respectively.

This proves the claim. By (1), $R(K[6])=R_*$ in both cases.
Any limit of displacements with norm approaching this radius must
be $z_*$ or $-z_*$, and both are such limits. At either point
there is contact. These statements concern the outer approximation.
The [actual Cantor sets](inward.md) have strictly smaller radii.
