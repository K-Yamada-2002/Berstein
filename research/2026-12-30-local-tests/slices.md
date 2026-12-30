# Prescribing two prefixes inside any marked neighborhood

Use $J_0=[4.1,4.52]$, the classical Markov spectrum $M$, and
the [notations for the fibers and dimension function](../2026-12-28-slices/README.md).
We work in the bilateral shift with $h_0=H=t$. A neighborhood
may prescribe the central digit and **any** two finite outward
prefixes of such a word. Write $F_t(\mathcal O)$ for this part of
the planar fiber, and use the same convention for the strict fiber
$F_t^*$ and its eventually binary part $F_t^{(2)}$. The latter
requires all digits sufficiently far from the center to belong to
$\{1,2\}$.

**Theorem.** For Lebesgue almost every $t\in J_0\cap M$ and every
such $\mathcal O$,
$$
 \begin{aligned}
 \dim_H F_t^*(\mathcal O)&=\dim_H F_t(\mathcal O)
  =\dim_P F_t(\mathcal O)=\overline{\dim}_B F_t(\mathcal O)=2d(t)-1,\\
 \dim_H F_t^{(2)}(\mathcal O)&=\dim_P F_t^{(2)}(\mathcal O)=2d_2-1 .
 \end{aligned}
$$
Here $d_2$ is the dimension of the full binary CF set. In particular
strict, eventually binary realizations are dense in each such
whole marked fiber.

There is also the following **simultaneous** approximation. For
each sufficiently small $\eta>0$, with an exceptional set of
Hausdorff dimension less than one depending on $\eta$, there
exists $\sigma>0$ independent of $t$ and the neighborhood.
For every sufficiently large real $v$ (depending on $t,\mathcal O$),
prescribe
$$
        x_1,x_2\in[0,1],\qquad
        e^{-\sigma v}\le\alpha_j\le e^{\sigma v},\qquad
        |z|\le e^{\sigma v}.
$$
There are at least $\exp((2d(t)-1-\eta)v)$ pairs of even
outward words $A_1,A_2$ extending the neighborhood. The words
can be taken incomparable by prefix on each coordinate. With $b_0$
the central digit they have
$$
\begin{aligned}
 \left|b_0+F_{A_1}(x_1)+F_{A_2}(x_2)-t-e^{-v}z\right|
        &\le e^{-(1+\sigma)v},\\
 \left|\log F_{A_j}'(x_j)+v-\log\alpha_j\right|
        &\le e^{-\sigma v}.                                      \tag{8}
\end{aligned}
$$
These words allow a common fixed sufficiently long pad of twos at
each end. All old sites other than 0 then have height at most
$t-\Delta$ for some $\Delta>0$ independent of $v$ and the choices
in (8), for arbitrary infinite exteriors in the working alphabet
after the pads. The estimates (8) themselves use the specified
$x_j$, which need not be fractions of those exteriors.
Below $4.49$ all the construction uses three digits, aside from
the single possible exceptional height of the constant 4 word.
In that case one may use arbitrary ternary tails after the pads
when bounding the old sites. Heights **in** the exterior still
require a separate bound.

## Keeping the mark fixed

First remove a set of heights of dimension strictly below one.
For fixed $j>0$ fix the middle digits from 0 through $j$ and
parametrize by the left arm $x$ and the right tail after $j$.
All digits are at most 4. As a function of $x$ the derivative of
$h_0-h_j$ is bounded below by $1-(5/6)^2$ since the other term
involves at least one digit map on $[1/5,5/6]$. Dependence on
the remaining tail is uniformly Lipschitz. Thus at equality $x$
is a Lipschitz function of a subset of the four-digit CF set,
by comparing two solutions one coordinate at a time. The height
is Lipschitz there too. That CF set has dimension less than one.
For example, first-level intervals omit a fixed open subinterval,
and the bounded distortion of every prefix removes at least a
fixed proportion of length in each step. Hölder's inequality with
at most $4^n$ intervals gives a contracting sum of powers strictly
below one. Reflect for $j<0$ and take the countable union. Every
remaining marked word has strict inequalities at each individual
noncentral position, though not necessarily a uniform gap.

Use the finite threshold choices, two alphabets, bridges, and
successful scales of [the earlier interpolation](../2026-12-28-slices/marked.md).
Here are the details of the localization. Fix the prescribed
neighborhood, and take a marked witness in it. Except on a set
of dimension at most $.97$, for all large $N$ this witness has
more than $N/10$ successes in $N$ scales, by
[the counting argument](../2026-12-28-slices/tree.md).
At a successful scale $r=B^{-k}$ one can insert a bridge
on each side and a sufficiently long pad of twos. All old sites
at distances greater than a fixed $j_0$ then have heights below
$t-4r$, for every continuation in the working alphabet. This
uses the two witnesses on each arm in that proof, without any
restriction on the other arm after its pad. The central value
changes by at most $2r$. At the finitely many nearer sites,
uniform contraction makes every change arbitrarily small, so for
all large successful scales their heights are also below $t-4r$
by the individual strict inequalities. Insertions and pads
satisfy the same bound by their fixed ceilings. We keep the very
same center. The prescribed words are preserved at all sufficiently
fine scales.

Choose each pad long enough for the free graph loops of that
proof, extending by one digit if necessary so the resulting
two prefixes $P_1,P_2$ are even. Using any finite concatenations
of the chosen loops and a further sufficiently long pad gives
the same fixed gap on all noncentral old sites. Indeed the loop
portion, bounded on both sides by twos, has a strict ceiling
below the lower threshold for the chosen height range. Enlarging
the pads makes the effect of both arbitrary exteriors uniformly
smaller than half that slack at every loop site. This argument
works also without a terminal pad for an infinite concatenation.
For the ternary range all digits used are ternary. Padding 2
itself has height below 4.

## Local compact sets

Use the three grids of the counting argument. At a successful
scale as above one of their cells $I$ of length $64r$ contains
$[t-4r,t+4r]$ in its interior. For a fixed alphabet, threshold
choice and neighborhood, flag only cells that have an interpolation
as above **in that neighborhood** with the mark kept at 0.
Choose one law there, requiring the interval inclusion and the
gap $4r$ at its source height. All the new central values are
within $2r$ of the source height, so for every target in the
image the same noncentral bounds have gap at least $2r$.
A different witness in the cell can therefore supply the law.
Normalize $I$ to $[0,1]$ and take as summands $F_{P_j}/|I|$
with constant translations so the sum includes the central
digit and the origin adjustment. These summands have uniformly
bounded second derivatives and uniform upper and positive lower
derivative bounds. Indeed $r/B<\ell_{\rm cut}\le r$ and only
boundedly many digits were added.

For each such law use the strengthened compact set of
[the local limit](windows.md). For the dimension and approximation
claims take the loop system with $D$ arbitrarily close to $d(t)$
from below, using the finite choices for a fixed tolerance.
For the assertion on eventually binary dimensions repeat with
the full binary even blocks and $D$ just below $d_2$, as in
[the binary argument](../2026-12-28-slices/binary.md).
All free tails give genuine maxima at 0 and the change from
free tails to planar arms is bi-Lipschitz for this fixed cell.
For clarity, each threshold calculation uses sufficiently
small cells that every image value stays inside its open
threshold interval.

The [restart proof](../2026-12-28-slices/tree.md#charging-the-whole-duration)
applies verbatim. The flags still occur along a positive
proportion of the ancestors in one of the three grids for each
large final level. Compact sets on the flagged cells have a
common bound strictly below one on the sum of powers of rejected
relative lengths, with exponent strictly below one. Therefore the
heights in question outside their union have Hausdorff dimension
less than one. The scale at which a particular neighborhood or
a particular witness starts giving these flags need not be uniform.
One may take a countable union over all starting levels and
neighborhoods, with the same dimension bound. This proves the
localized lower dimensions to any fixed tolerance. The earlier
upper dimensions already apply to the complete sets. Letting
the tolerance tend to zero proves the first assertions, with a
null exceptional set.

## Physical units

For a point in one of the first family of compact sets, fix that
cell $I$ for the rest of the proof. Choose $a$ in (7) sufficiently
small for the tolerance, and $\sigma<a/20$. Put
$$
 V=v+\log|I|,\qquad u=\lfloor(1-a/3)V\rfloor,\qquad
 u_j=V-\log\alpha_j .
$$
Then $|u_j-u|\le au$ and $|e^{-V}z|\le e^{-u}$ for all large $v$.
Apply (7) to the normalized height with this displacement.
Multiply heights and derivatives back by $|I|$. The inequalities
$4|I|e^{-(1+a)u}\le e^{-(1+\sigma)v}$ and
$2e^{-au}\le e^{-\sigma v}$ hold for large $v$, proving (8) with
$A_j=P_jw_j$. First make $2(d(t)-D)$ less than $\eta/3$,
then take $a$ small enough that
$(2D-1-6a)(1-a/3)>2d(t)-1-\eta$. This absorbs the fixed scaling
and integer rounding in the multiplicity. There are only finitely
many threshold systems for fixed $\eta$, so one positive $\sigma$
works throughout.
