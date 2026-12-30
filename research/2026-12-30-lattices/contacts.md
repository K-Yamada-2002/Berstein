# Contacts for the two transfer languages

Use the [survival conditions](lattice.md), the [distance to $o$](drift.md),
and either family in [the word bound (10)](weights.md).

## Survival at a given relative scale

Stop words $W$ at the first $\ell_W\le h$. For any lattice
$\Lambda$, let $D=d_0(\Lambda)$. There is an $\eta_0>0$ such that
$$
 \sum_{\substack{W\ {\rm stopped}\\ W\ {\rm survives\ from}\ \Lambda}}
       \ell_W^s\ll
                 \left(\frac{h}{D+h}\right)^{\eta_0}
                  \qquad(0<h\le1).                            \tag{28}
$$
In this sum words must belong to the language. This bound also
holds on suffixes, dropping the restrictions due to the preceding
word. By scaling the right hand side by a fixed constant, the
test need only run to the first scale $\le C h$, for any fixed
$C\ge1$, by summing over the boundedly many further digits.

First, for $D$ bounded below, the first
$\lfloor\log(1/h)/(2\log(A+1))\rfloor$ digits fit within each
such word. Use (10) on those digits and the comparable-scale
weight bound on the remainder, as in
[the covering proof](cover.md#any-fixed-projectivity).
This proves (28) in this case, with a constant depending on
the lower bound. For $D\le h$ use the total weight bound.
It remains to obtain uniformity as $D\downarrow0$ with
$\tau=h/D$ small.

Take the closest lift $I+D Z$, with $\|Z\|=1$. Its traceless
part has norm bounded below, since the trace of $Z$ is $O(D)$.
Along any word let $P$ be the first prefix at which
$$
                  D\|B_P^{-1} Z B_P\|\ge \sigma ,
$$
where $\sigma>0$ is a sufficiently small constant, and $D<\sigma$.
The left side then belongs to $[\sigma,C_A\sigma]$ since one
step has bounded norm. This is the closest lift distance
$d_0(\Lambda_P)$ by local uniqueness. Also $\ell_P\ll D$
since the conjugation has norm $O(1/\ell_P)$.

Wait at most to the first scale $\ell_U\le D\sqrt\tau$.
For the words reaching $P$ by this time, $\ell_P\gg D\sqrt\tau$
and $d_0(\Lambda_P)\ge\sigma$. Apply the preceding bounded-away
case at relative scale $h/\ell_P$ in each such prefix. More
explicitly all suffixes ending at the original stop have scale
comparable to $h/\ell_P$, and they contain a common initial
length $\lfloor\log(\ell_P/(4h))/(2\log(A+1))\rfloor$ on which
(10) applies. The result is a gain $O(\tau^c)$ for some $c>0$.
Summing the prefix weights costs only $O(1+\log(1/\tau))$,
by the range of $\ell_P$ and the comparable-scale bound.

Otherwise with $x_U=F_U(0)$ we have
$$
             |(1,-x_U)Z(x_U,1)^t|
                    \le \sigma\ell_U/D\le \sigma\sqrt\tau .
$$
The polynomial's coefficient norm is bounded below by an
absolute constant. In $[0,1]$ this sublevel set is covered by
at most two intervals of length $O(\tau^{1/4})$. For example
interpolating at three equally spaced points on one interval
of length $l$ bounds all coefficients by $C\sqrt\tau/l^2$.
The full $U$-interval lies in an enlargement by $D\sqrt\tau$.
Stop at the earlier scale $\tau^{1/4}$. Boundedly many such
earlier cylinders meet these intervals, and the remaining
suffix sum is bounded by the comparable-scale bound. The cost
is $O(\tau^{s/4})$. This and the previous estimate give (28),
after reducing the power to absorb the logarithm.

## Quantitative bound for projective maps

For $G$ in a compact family of normalized projective matrices
with absolute determinant one, let $D(G)=d_0(G^{-1}\mathbb Z^2)$.
Then
$$
 N_h\{x\in\mathcal K:\operatorname{dist}(G x,E_A)\le h\}
        \ll h^{-s}\left(\frac h{D(G)+h}\right)^{\eta_0}.         \tag{29}
$$
Here $G x$ denotes projective action. Take the bounded initial
prefix in the proof of [the covering estimate](cover.md).
The initial lattice distance after this prefix is comparable
to $D(G)$ by conjugation in both directions. For bottom right
entry $d$ as there, (1) requires survival at least to the
first relative scale $\le C h$, where $C$ can be taken fixed
and large. Indeed through that stop $|d|^2$ times the square
of the new continuant, times $4h$, is at most $\epsilon_0$
by taking $C$ large enough relative to $4(A+1)^2|d|^2/\epsilon_0$.
Apply (28) and count the cylinders. This argument includes maps
with poles, using the compact set of eligible inputs away from
the pole. For larger $h$ use the one-arm bound.

More generally after an arbitrary prefix $P$ of scale $R$
with $|d|\asymp R^{-1/2}$ and $0\le c/d\le1$, the same proof
at relative scale $h/R$ gives
$$
  C (R/h)^s
    \left(\frac{h/R}{d_0(B_P^{-1}G^{-1}\mathbb Z^2)+h/R}\right)^{\eta_0}
                  \qquad(0<h\le R)                              \tag{30}
$$
as an upper bound on the number in that prefix. The constant is
uniform for fixed comparison constants on $|d|$. A fixed multiple
of $h$ in the tolerance changes only constants.

## The transfer languages

Use either cp35 or nine, with the all-2 past as in
[the contact problem](../2026-12-30-either/README.md).
Let $K$ denote that forward set, $s=\dim_H K$,
$X=1+1/(2+K)$ and $Y=X\cup(-X)$. The required graph
hypotheses of [the weight proof](weights.md#strongly-connected-finite-graphs)
are verified in [checks.py](checks.py) on the
[proper prefix graphs](../2026-12-30-overhang/models.py).
All bans contain 3. From the vertex for a 3 we can read a run
of 2s as long as the maximal ban, so the resulting suffix state
agrees with that for the all-2 past. All vertices reachable
from this state return to it (128 vertices for cp35, 20 for
nine). All binary words can be read from it. Thus the dimension
of every nonempty cylinder in $K$ is $s$.

Take $T=K,X$ or $Y$. For all sufficiently small normalized
displacements from the identity we have
$$
 N_h\{x\in T:\operatorname{dist}(G x,T)\le h\}
        \ll h^{-s}\left(\frac h{\|G-I\|+h}\right)^{\eta_0}.
                                                                  \tag{31}
$$
Use the lift close to the identity. For $K$ apply (29), using
$K\subset E_4$ and $D(G)\asymp\|G-I\|$. For the two other
sets, opposite signs cannot mix at small tolerances. Conjugate
by $x\mapsto\pm(1+1/(2+x))$, with a unimodular matrix.
Both distances on the line and matrix distances near the
identity change by bounded factors. In particular (31) applies
directly to the [absolute-value condition](../2026-12-30-either/alternative.md).
It is of the correct order when $\|G-I\|\le c h$ with sufficiently
small $c>0$, since all of $T$ then qualifies and $N_h(T)\asymp h^{-s}$
by the two word bounds on the graph.

## Exact dichotomy for projective maps

For **any** nonunimodular $G$, the upper box dimension of
$T\cap G^{-1}T$ is at most $s-\eta_0$. Indeed for any of the
source and target sign choices the transformed map remains
nonunimodular by taking unimodular changes on both sides.
Use (29) for that fixed matrix. In contrast, for unimodular $G$
every point of this intersection lies in an entire cylinder of
$T$ mapped onto another such cylinder. Here a cylinder fixes a
sign when applicable. Thus the intersection is empty or a finite
union of cylinders and has dimension $s$ when nonempty.

For the latter assertion work in $K$ with a unimodular map.
At every irrational input this map is locally a replacement of
one finite continued-fraction prefix by another, using the
integer part as well. For clarity this follows from the generators
$z\mapsto z+1$, $z\mapsto -z$, $z\mapsto 1/z$ of the integral
projective group (Euclidean algorithm). Translations change
only the integer part. For a negative sign complement the
fractional part. Explicitly, $1-F_j(z)=F_1 F_{j-1}(z)$ if $j\ge2$,
and $1-F_1 F_j(z)=F_{j+1}(z)$ for $j\ge1$.
For the reciprocal on positive irrationals insert or drop the
initial zero integer part in the continued fraction. All
intermediate values are irrational. These finite replacements
therefore compose by extending the prefixes by common digits
as needed. For an actual contact, extend by at least the maximal
ban length into the common tail. The two suffix states now
agree, so **every** allowed continuation works in both directions.
Compactness gives a finite subcover. This proves the dichotomy
without assuming graph paths for the action of a general $G$.

Neither small upper box dimension of the contact nor (31) decides
whether it is empty. The uniform existence question in (H) remains.
