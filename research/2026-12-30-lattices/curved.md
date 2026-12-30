# Curved tests on the arms

We give an extension of [the projective bounds](contacts.md)
which also indicates a limitation on seeking many *identical*
representations by an analytic change of coordinates. Use a
one-sided set $\mathcal K$ with the word hypotheses there, for
example the full arm projection of $X_t$ or the transfer graph
from the all-2 past, and the corresponding $s$. In particular
one can take $\mathcal K=E_2,E_3,E_4$ by the one-vertex graph
case with target $E_4$.

Let $I$ be a compact interval and $f$ a $C^{2+\beta}$ function
on a neighborhood of $I$, $0<\beta\le1$, with nonvanishing
derivative there. Set
$$
     A_f=\{x\in I\cap\mathcal K:f(x)\in E_A\}.
$$
Then for some $\eta_1>0$ depending only on the word estimates,
the alphabet and $\beta$,
$$
 \dim_P\left(A_f\setminus
    \bigcup_{U\ \mathrm{unimodular}}\{x:f(x)=U x\}\right)
                                  \le s-\eta_1 .               \tag{32}
$$
For nonconstant real analytic $f$ on a connected neighborhood
of $I$ **other than a unimodular projectivity**, (32) holds on
all of $A_f$ with the same exponent for $\beta=1$, even with
critical points. If additionally $f'$ is nonvanishing on $I$,
there exists $\eta_f>0$ such that
$$
 N_h\{x\in I\cap\mathcal K:\operatorname{dist}(f(x),E_A)\le h\}
                         \ll_f h^{-s+\eta_f}.                   \tag{33}
$$
The exponent for this uniform-scale bound may depend on $f$.
We do not assert (33) at arbitrary critical points.

## Proof

On a small fixed neighborhood of $I$ with $|f'|$ bounded below,
use the projectivity
$$
 g_x(z)=f(x)+\frac{f'(x)(z-x)}
                     {1-\frac{f''(x)}{2f'(x)}(z-x)} .
$$
Its value and first two derivatives match at $x$. It has a
continuous choice of normalized matrix $G_x$ on this interval,
with determinant of modulus one. This is a compact family.
In a fixed neighborhood of the diagonal the error at $z$ is
$O(|x-z|^{2+\beta})$ by Taylor's formula. The denominator
of the normalized lift at $z=x$ is bounded away from zero.

Take $R=h^{1/(2+\beta)}$ and first stops $P$ with $\ell_P\le R$.
Choose one point $x$ of the test set in each occupied cylinder.
Throughout that cylinder we may replace $f$ by $g_x$ at
tolerance $C h$. For all sufficiently small $R$ the bottom
entries $(c,d)$ of $G_x B_P$ satisfy $|d|\asymp R^{-1/2}$
and $0\le c/d\le1$ uniformly, by the last digit argument in
[the lattice test](lattice.md#application-along-a-word).

Use the following alternative for the starting distance in (30).
If $D_P=d_0(B_P^{-1}G_x^{-1}\mathbb Z^2)<1$, a closest lift
has the form
$$
                  B_P^{-1} G_x^{-1} U B_P ,
              \quad U\in\mathrm{GL}_2(\mathbb Z).
$$
Indeed one can change an integral basis on the right by $B_P$.
Consequently
$$
                    \|G_x-U\|\le C D_P/R.                      \tag{34}
$$
If $G_x$ stays at positive distance from all unimodular matrices,
$D_P\gg R$. The relative tolerance in (30) is $h/R=R^{1+\beta}$.
Each prefix now costs $O((R/h)^s R^{\beta\eta_0})$ balls.
There are at most $C R^{-s}$ prefixes. On each compact subinterval
where $G_x$ avoids these matrices this proves the upper box bound
with exponent $s-\beta\eta_0/(2+\beta)$. By discreteness and
continuity, countably many such intervals cover all points off
that closed set. If $G_x$ itself is unimodular, then $f(x)$ is
a unimodular image of $x$. This proves (32) by countable stability
of packing dimension.

For nonconstant analytic $f$ each coincidence in (32) with a
fixed unimodular map is isolated unless the maps agree identically,
by clearing its denominator. There are countably many such
maps. Critical points are isolated too. Take countably many
intervals avoiding them to obtain the assertion about (32).

For (33) take $\beta=1$. At $D_P\ge R^{3/2}$, (30) still gives
a gain $R^{\eta_0/2}$. In the remaining cylinders the selected
$x$ lies by (34) within the condition $\|G_x-U\|\le C R^{1/2}$
for some $U$ from a fixed finite list. For each one there is
an entry of the analytic difference $G_x-U$ not identically
zero. Its zeros in $I$ have finite order, uniformly bounded
by some integer $m\ge1$ over the list. The condition is covered
by boundedly many intervals of length $O(R^{1/(2m)})$, by
factoring at these finitely many zeros. The entire cylinders are
within $R$ of those intervals. The one-arm local cover estimate,
using the [same stops as (24)](spectrum.md#upper-estimates) or
the graph weight bound, now costs $O(h^{-s} R^{s/(2m)})$.
This proves (33).

## Consequences for transfer

For $T=K,X,Y$ in [the two transfer models](contacts.md#the-transfer-languages)
and a nonconstant analytic map on a connected neighborhood,
full packing dimension of $T\cap f^{-1}T$ forces a unimodular
projectivity. For separate sign choices, precompose and
postcompose with the unimodular coordinate changes there.
Near an actual contact these compositions are analytic. One
can use countably many subintervals around the contacts, and
the packing bound is uniform on them. If a composition is
unimodular on any such interval, so is the original function
there, hence on its entire connected domain by the identity
theorem. With the exact cylinder statement this characterizes
full-dimensional contacts. For example a nonconstant analytic
map sending all of $K$ into $K$ must act by finitely many prefix
replacements.
