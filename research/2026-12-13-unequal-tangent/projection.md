# Uniform relative distance from the asymmetric maximum

With [the notation of the main proof](README.md), for either sign,

$$
 0<t\le 2.8\cdot10^{-7}
 \quad\Longrightarrow\quad
 \operatorname{dist}(R\pm t,S)\le t/(2\cdot10^9+1).
$$

As $R\in S$, an open interval disjoint from $S$ and contained
in this neighborhood lies on one side. If its width is $w$ and
its nearer endpoint is at distance $d$ from $R$, the midpoint
gives $w/2\le(d+w/2)/(2\cdot10^9+1)$, hence $w\le d/10^9$.
The assertion applies also to either classical spectrum.

[Driver](project.py) · [Projector patch](placements.patch) ·
[Results](projections.json) · [Reproduction](experiments.md).

## Independent coordinates

Use $U1^n$ and $V1^n$ before the two variable tails, for $n\ge0$.
For $i=U,V$ and $p=(-r)^n$ put

$$
 \eta_i=e_i/e_U,\quad
 \beta_i=\eta_i(\varphi+s b_i p\alpha),\qquad
 \gamma_i=\eta_i(1-s b_i p),\qquad
 W_i(z)=1+\frac{(s/\eta_i)(z-\alpha)}{\beta_i+\gamma_i z}.
$$

Then $W_i'(z)=5/(\beta_i+\gamma_i z)^2$ and
$1-W_i(z)=\eta_i^{-2}T(z)/(1+b_i pT(z))$.
By (1) the marked height is exactly
$R+Ap(2-W_U(z_U)-W_V(z_V))$. For $q_n(d)$ the target in
these sum coordinates is $2-d$.

For each arm require the remaining tail to begin with `11`
and to avoid `131`. The stems introduce no further `131`
outside the mark. Hence every other 3 has a neighbor at least
2 and its height is at most $4369/1032<4.2336$. The projected
mark is above 4.2338 even with the indicated errors, so it is
maximal. Increasing centered blocks separated by twos yield
the same limsup. No `131` can arise at these joins. When
$p=0$ the left extensions of the two remaining tails by ones
also avoid `131`. They belong to $K_R$ and
$2-W_U(z_U)-W_V(z_V)\in C_R$.

## Coverage with finite precision

For each range the error in $2-d$ is at most $1/B$.

| Range of $d$ | $B$ | Projected bands |
|---|---:|---:|
| [0.00275, 0.0075] | 730,000,000,000 | 4,135,312 |
| [0.0075, 0.019] | 270,000,000,000 | 3,775,976 |

Each range uses 33 parameter boxes. Enclose the parameters for
$n=0,\ldots,31$ separately, then use one box from
$p\in[-r^{32},r^{32}]$ covering every later power and zero.
All placements are rounded outwards at scale $2^{48}$.
Thus $\operatorname{dist}(d,C_R)\le1/(270\cdot10^9)$ throughout
$D$. For physical parameters the error is at most $Ar^n/B$.
In each range $Bd>2\cdot10^9+1$. Since $0.019r^2>0.00275$
the ranges overlap at successive scales of each sign, and
$0.019Ar>2.8\cdot10^{-7}$ reaches the stated radius on both sides.

## Checked projection

The replay regenerates the [one-ban graph and table](../2026-12-13-shared-shapes/README.md#finite-precision)
with 18 side states, 64 moving atoms and 310 ratio bins of pitch
$509/500$. The integer checker verifies all 2,943,586 claims beyond
the initial estimates, through level 52. Positive dependencies
use strictly lower levels. For an atom of level $h$, the error
is at most $\sqrt{2^{-h}w_iw_jD_iD_j}$ where $w_i$ is 2 or 3
according to parity and $D_i$ is the absolute derivative at the
minimizing tail.

The [projector](../2026-12-13-shared-shapes/cover.cpp) now keeps
separate trees for the two arms. For a prefix with rows
$(a,b),(c,d)$ after the fixed stem and $n$ ones, the effective
bottom row is
$(u_i,v_i)=(\gamma_i a+\beta_i c,\gamma_i b+\beta_i d)$.
The code encloses the numerator and denominator independently,
checking $u_i/v_i$ strictly inside the side's shape range with
one dyadic unit of clearance. At a minimizing tail $\xi_i$ write
$E_i=u_i\xi_i+v_i$. The shared numerator 5 gives $D_i=5/E_i^2$.
Intersect all masks for the possible bins of $(E_i/E_j)^2$.
With integer lower bounds $l_i\le E_i$, the advance must satisfy
$5B\sqrt{2^{-h}w_iw_j}\le l_i l_j$ using an upward rounded root.
The projected interval is rounded inward, and the advances cover
the full outward rounded window. A floating estimate suggests a
starting bin. Integer comparisons check the actual inclusion.

Prefix entries are below $2^{24}$, $1024 E_i$ is bounded above
by $2^{36}$ and the two bottom coefficients of a placement sum
to less than 4. With signed 128-bit intermediates, the aligned
shape and anchor products are bounded by $2^{124}$ and squared
bin comparisons by $2^{125}$. The derivative criterion includes
the factor 5 for both placements. All 7,911,288 advances passed.
These estimates certify positive accuracy. They leave exact
coverage open.
