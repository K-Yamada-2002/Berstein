# Uniform bounds for two heights

For **every** $g\in\mathrm{PGL}_2(\mathbb R)$ there are distinct
endpoints $x,y$ with
$$
 \max(m(x,y),m(gx,gy))\le B=\frac{6\sqrt{1495}}{53}
                          =4.37719583302215\ldots .             \tag{3}
$$
For irrational $g$, and rational $g$ of sufficiently large primitive
determinant, one may use
$$
 E_{11}=\frac{87886987}{19977326}-\frac{\sqrt{10}}{547324}
                                    -\frac{\sqrt{165}}{146}
        =4.31135005545257\ldots                                 \tag{4}
$$
instead. For rational $g$ the two endpoints can be chosen to
be quadratic conjugates in both assertions. We use the
[orbit and height conventions](orbits.md). The assertions are
upper bounds on the infimum over pairs. They do not prescribe
the value at a cut.

## Turning one rational contact into both endpoints

Suppose an integral $M$ with nonzero determinant sends a forward
fraction to another forward fraction, both given by paths on finite
digit graphs with digits $1,2,3$. Use $[u]$ for the continued
fraction matrix of a word $u$, in reading order. Advance the
prefix $U$ or $V$ of smaller continuant, breaking ties arbitrarily.
Both grow without bound, their continuant ratio stays in $[1/4,4]$,
and the integer matrices $H=[V]^{-1} M[U]$ stay bounded. The
[determinant estimate](../2026-12-29-rational-contacts/decision.md)
uses only the entry bound on $M$, which can be replaced there by
any larger constant. In particular the determinant of the two main
column approximations vanishes.

Choose two times with identical $H$ and the same two terminal
graph vertices, separated enough that both intervening words
$u,v$ are nonempty. Then
$$
                         H[u]=[v]H.
$$
The attracting and repelling fixed points of $[u]$ are
$[0;\overline u]$ and $J[0;\overline{u^{\rm rev}}]$. This follows
also by transposing the product and using $J$. They are quadratic
conjugates, since a periodic positive-digit continued fraction is
irrational. The matrix $H$ sends them respectively to the analogous
two points of $[v]$. These are pairs at cuts in the two **bilateral**
periodic paths. If the heights on all periodic paths are at most
$T>4$, (1) gives both desired bounds for $H$. Unimodular changes
recover $M$, and every representative of its double orbit.
Rational projectivities carry conjugate pairs to conjugate pairs.

## A contact for every positive integer

Use the three bans `1313`, `3131`, `21312` on digits 1 to 3.
All bilateral paths give heights at most $B$. In fact the
[competitor check](../2026-12-28-projective/README.md#all-noncentral-heights)
at the first ordinary entry examines every 3 edge, permits the
entire reverse and forward graphs on its two sides, and only
enlarges the reverse graph by adding paths through the mark.
Digits 1 and 2 always give heights below 4.

For a matrix $M$ and the two integer charts $C_i,C_j$ in
[ordinary.json](../2026-12-28-projective/ordinary.json) put
$$
 \begin{pmatrix}P&-Z\\G&Q\end{pmatrix}
                        = C_j M\operatorname{adj}(C_i).
$$
In coordinates $X=C_i(x),Y=-C_j(y)$ the equation $M x=y$ is
$PX+QY+GXY=Z$. Membership in one of the original cells with
sign $-1$ in the [projective cover](../2026-12-28-projective/cover.md)
gives a forward contact. We may exchange $P,Q$ and $i,j$ upon
negating $G,Z$, by the substitution $(-Y,-X)$.

For $1\le n\le90000$, [entries.py](entries.py) supplies
$a,d,i,j$ such that $M=(a,ad-n;1,d)$ works. The independent
[replay](replay.py) recomputes the equation by evaluating the
cleared determinant at four pairs of arguments and checks an
original band using rational arithmetic. The lower left entry
proves primitivity. For 89,940 choices it suffices to use $i=j=3$.

For $n>90000$ use (2). Since $s\ge600$,
$$
       0\le\Delta/s\le .060,\qquad |b|/s\le .030,\qquad
                              0<1/s\le .002.
$$
For instance $\sqrt{1200}<35$ and all three bounds from (2)
decrease after division by $s$. Take $i=j=3$. For the whole box
$$
       1000M/s=\begin{pmatrix}500-e&b'\\c'&500+e\end{pmatrix},
        \qquad 0\le e\le30,\quad |b'|\le30,\quad 0\le c'\le2,
$$
use the same coefficient formula and put $S=P+Q$.
The eight corners satisfy
$$
  S>0,\qquad \min(P,Q)\ge S c_{10}/2^{32},\qquad
  |G|\le S R_3/2^{32},\qquad |Z|+|G|/16\le S/4
$$
by [replay.py](replay.py), function `cone`. Here $c_{10}$ and
$R_3$ are the indicated cut and radius in the cover. These
conditions are intersections of linear halfspaces and remain
true on the box. After exchanging if needed, $Q/S$ belongs to
cut bin 10 or 11. Both rows 814, 815 include $[-1/4,1/4]$ for
the diagonal parameter, and the last inequality brackets a root
of $S t+G t^2=Z$ there. This completes the rational case of (3).

At the identity the forward contact with $i=j=3$ is interior
by the same rows, since the coefficients are proportional to
$(P,Q,G,Z)=(1,1,0,0)$ and the two orders are allowed.
The vertex has label `2` and a 2 self-loop. The language is
reversal invariant. The common-cylinder argument and irrational
orbit density in [the orbit proof](orbits.md) prove the remaining
case of (3).

## The tighter bound without a finite threshold

Take the reachable graph of [the eleven rules](../2026-12-29-reserved/README.md),
$o=16$, and $\rho=\sqrt2-1$. An open neighborhood of the identity
gives forward contacts with $K_o$. Indeed in the $p_\rho$
coordinates use
$$
           p_\rho(y)=h+A p_r(x),\qquad y=g x .
$$
Every $g$ close to the identity has this form with $(h,A,r)$
near $(0,1,\rho)$, by dividing the denominator by its constant
term. At $x=y=\rho$ the constant path lies in $K_o$ and has
arbitrarily late strings of 16 twos. Thus the
[stable interior statement](../2026-12-29-reserved/applications.md)
applies to $h=0$ at the reference coefficients.

We check the heights separately since this directed graph was
used with fixed entrances. For any $x,r\in F_{22}K_o$ the pair
$(x,Jr)$ gives all heights at most $E_{11}$. For a site in one
of the two free paths, its input from the other side, measured
at the beginning of that free path, is in $F_{2222}([0,1])$.
In the eleven-rule height check follow the fixed entrance ending
at 1, then use either `122` or `1222` before entering the same
free path. Both return to 16 by the [binary transition check](../2026-12-29-marked-distance/cycles.py)
(`pasts`). The two input values are $F_{22}F_1(z)$ and
$F_{222}F_1(z)$, where $0<z<1$ is the earlier inward fraction.
They bracket the entire indicated interval, since $F_1(z)>1/2$
and $F_2([0,1])=[1/3,1/2]$. The common intervening digits up to
the site act monotonically. Therefore the checked noncentral
bound holds also for its actual value. This works for either
orientation. Sites in the four twos give heights below 4.

As before, conjugation now gives simultaneous contacts with
these two cylinders for all $g$ sufficiently near the identity.
Equation (2) and orbit density give (4). For a rational map
one may additionally apply the periodic extraction to the
forward contact on $K_o$. Every bilateral periodic path in this
reachable graph satisfies the bound, by following a finite
connector from $o$ and repeating the period to infinity on one
of the free paths above, then shifting along whole repeats.
This avoids any assumption of reversal symmetry for this graph.

## An arithmetic application

Take $g(x)=nx$ in (3). For each positive integer $n$ there
exists a real quadratic irrational $\xi$ with
$$
                  \max\{\lambda(\xi),\lambda(n\xi)\}\le B,
$$
with $E_{11}$ available for all sufficiently large $n$. Here
$\lambda$ is the ordinary Lagrange constant in the limsup
convention. Indeed for $p/q\to x$ the factor
$|x-y|/|p/q-y|$ tends to 1 in (1), so $\lambda(x)\le m(x,y)$.
The two continued fractions can both be taken eventually
on the three digits, by the periodic construction and the
elementary continued fraction equivalence under $\Gamma$.

For prime $p$ this gives the same upper bounds for
$\min {\cal L}_p$ in the notation of
[Dong, Dupont, O'Dorney and Waitkus, INTEGERS 25 (2025), A47](https://math.colgate.edu/~integers/z47/z47.pdf#page=2).
For clarity, in the definition with weight $\gcd(q,p)$ a
denominator divisible by $p$ gives the ordinary expression
for $p\xi$ after canceling $p$, and all other denominators give
that for $\xi$. Conversely every approximation to $p\xi$ divides
by $p$ to give one to $\xi$, possibly with a further gain after
cancellation. This proves the formula with the maximum.
For composite $n$ this two-term argument does not cover all
divisors. We do not obtain the sharper proposed bound
$\sqrt{7157}/23$ for primes
([their Conjecture 28](https://math.colgate.edu/~integers/z47/z47.pdf#page=28)).
