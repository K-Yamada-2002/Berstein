# Reading both heights on just the crossed sides

Take a generic pair as in [the construction](cells.md). Let $x,y$
be two distinct directions, neither a site. Use any nonzero
representatives. At site $v$ write

$$
    h_v=\frac{[x,y]}{[v,x][v,y]},\qquad
    M=\sup_{v}h_v .
$$

These are invariant under simultaneous changes of coordinates
of absolute determinant one. With the red lattice $\mathbb Z^2$
and the blue lattice $g^{-1}\mathbb Z^2$ with $|\det g|=1$,
$M$ is exactly $\max\{m(x,y),m(gx,gy)\}$ with the
[usual normalization](../2026-12-30-two-lattices/orbits.md).

**Theorem.** In the combined tiling,
$$
       M=\sup_{uv\text{ crossed by }xy}\max(h_u,h_v).       \tag{3}
$$
The supremum may be infinite. Here and below we cross only
the sides of quadrilaterals. Either diagonal may be ignored.

## Two neighbors on the same side of the path

Fix a site $W$ and the notation (1),(2) in
[cells.md](cells.md). The two opposite-color neighbors $U,V$
of a single cell at $W$ have denominators $d,b$.
First we prove the bound
$$
       d^2+b^2+(1+\sqrt5)db\ge1 .                         \tag{4}
$$
It already holds if the pairing used $UV$. For a pairing
across $WR$ put $p=db$, $S=d^2+b^2$, $p_0=(3-\sqrt5)/4$.
If $p\ge p_0$, use $S\ge2p$. Otherwise (1),(2) give
$$
  1-p \le L=b\sqrt{1-3d^2/4}+d\sqrt{1-3b^2/4}.
$$
Indeed the positive upper bounds for $a,c$ in (1) are
$d/2+\sqrt{1-3d^2/4}$ and $b/2+\sqrt{1-3b^2/4}$.
Expanding $L^2$ gives
$$
 L^2\le S+2p\sqrt{1-3L^2/4}
      \le S+2p\sqrt{1-3(1-p)^2/4}.
$$
For the first inequality the square root is
$\left|\sqrt{(1-3b^2/4)(1-3d^2/4)}-3p/4\right|$.
Hence
$$
 \frac{1-S}{p}\le 2-p+2\sqrt{1-3(1-p)^2/4}.
$$
The right side increases up to $p_0$ by differentiation
($1-p>1/\sqrt3$ suffices), and there equals $1+\sqrt5$.

Suppose now both endpoints lie in $(U,V)$ in the chart at
$W=\infty$. Write $x<y$, $t=y-x=h_W$,
$l=x-U>0$, $r=V-y>0$. By (2)
$$
 l+t+r=\frac{1}{bd},\quad
 h_U=\frac{t}{d^2 l(l+t)},\quad h_V=\frac{t}{b^2 r(r+t)} .
$$
If both heights are at most $t$, completing squares gives
$$
   1\ge b\sqrt{1+d^2t^2/4}+d\sqrt{1+b^2t^2/4}.              \tag{5}
$$
For $k=t/2$, (5) is equivalent to
$\operatorname{arsinh}(kb)+\operatorname{arsinh}(kd)\le
\operatorname{arsinh}(k)$. Subtract the term for $d$ and apply
the hyperbolic sine to get
$b\le\sqrt{1+k^2d^2}-d\sqrt{1+k^2}$, or equivalently
$$
      b^2+d^2+2\sqrt{1+k^2}\,bd\le1 .
$$
Thus (4) implies the local rule
$$
 t>T_0:=\sqrt{2+2\sqrt5}\quad\Longrightarrow\quad
                   \max(h_U,h_V)>t .                       \tag{6}
$$

## A finite route to the crossing

Let $m_*$ be the right hand side of (3) and put
$L_*=\max(T_0,m_*)$. We may suppose $m_*<\infty$.

First consider a cell on the crossing chain. If the two crossed
sides are opposite, all four heights are bounded by $L_*$.
If they are adjacent, call the missed vertex $W$. The endpoints
lie between its two mixed neighbors in the chart at infinity,
so (6) bounds its height by $L_*$ too.

Now move outwards in the dual tree. A new cell shares a side
with its predecessor, both of whose heights are already bounded.
Both endpoints of the path lie on the predecessor side of the
common chord, since the path stays in that component. For each
new vertex the two endpoints therefore lie between its two
neighbors of this cell in the chart putting that vertex at
infinity. If the larger of the two new heights exceeds $L_*$,
(6) would give a still larger height at one of its neighbors
in the cell, which is impossible. Induction on the finite
distance to the chain bounds every site, hence $M\le L_*$.
This avoids an inference from an infinite sequence of strict
improvements.

## The small values

It remains to treat $M\le T_0<\sqrt8$. For either lattice use
its own basis. A simultaneous unimodular change puts one
endpoint in $(0,1)$ and the other below $-1$. Indeed for
convergents $p_n/q_n$ of the first, the inverse prefix map
gives the second as $-(q_n y-p_n)/(q_{n-1}y-p_{n-1})$.
Both errors have the same eventual sign and their absolute
values differ by a quantity tending to infinity since
$q_n-q_{n-1}\ge q_{n-2}$ and the endpoints are distinct.
Expand the first and the negative reciprocal of the second
to obtain the two arms at a cut. Each Perron height at any
cut is a difference of the two endpoints in some unimodular
chart, hence at most $M$ for that lattice. In detail,
$x=[0;a_1,\ldots]$, $y=-[a_0;a_{-1},\ldots]$ and moving the
cut uses $z\mapsto 1/z-a_1$ or its corresponding inverse.

All digits are at most two. If any 2 occurs next to a 1
the height there exceeds $2+1/2+1/3>\sqrt8$. All twos give
$\sqrt8$, leaving only all ones. In this last case the reduced
pair consists of the roots of $z^2+z-1$ and the site heights
are $\sqrt5/|p^2+pq-q^2|$ for primitive $(p,q)$, so $M=\sqrt5$.
On any crossed side of determinant $d$, alternation gives
$$
                   h_u h_v\ge 4/d^2>3 .                   \tag{7}
$$
Indeed in coordinates with $u=(1,0),v=(0,d)$ the endpoints
are $-r,s$ for positive $r,s$ and the product is
$(r+s)^2/(d^2rs)$. If either height were smaller than $\sqrt5$
the product would be at most $5/2$. This proves (3) in all cases.

## The local test at a side

Write $\xi_-=dr,\ \xi_+=ds$ in the same coordinates. The only
inequalities needed for $M\le T$ are, at every crossing,
$$
      \xi_-+\xi_+\le Td,\qquad
      1/\xi_-+1/\xi_+\le Td.                              \tag{8}
$$
In particular $d\ge2/T$ and $\xi+1/\xi\le Td$ for each of the
two individual values. The latter follows by eliminating the
opposite positive value in (8). Conversely, bounding each
individual value between $2/(Td)$ and $Td/2$ suffices, though
it is stronger than (8). The two ends of a path may then be
tested independently at its starting side. There is no assertion
that a path passing all these tests exists at $T=4.1$.
