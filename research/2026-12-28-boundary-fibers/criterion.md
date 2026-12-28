# A dimension criterion for the transfer hypothesis

This argument uses no finite recurrence assumption. It applies to
a finite strongly connected, right resolving continued-fraction
digit graph with digits in $\{1,2,3\}$, a 1 self-loop at a vertex
$a$ and a 2 self-loop at a vertex $o$. The vertices may differ.
These hypotheses include the three-word graph and the core of the
[nine-word background](../2026-12-23-short/README.md). Use
$K_i,p_r$, past shapes and $J_*=[6/25,41/50]$ as in the
[local theorem](tubes.md). Write $d=\dim_H K_i>0$. The dimension
is independent of $i$ by prepending connectors. All vertices
admit an Ahlfors $d$-regular path law, by the
[continuant pressure proof](../2026-12-28-double/loss.md#pressure-and-finite-multiplicity)
with deterministic output, disjoint first-digit ranges and
bounded connectors. Positivity follows also by two distinct
loops of equal length based at one vertex.

Use the [transfer hypothesis](../2026-12-21-transfer/README.md).
Here (H) means that for some $i,j$, at realizable past shapes $r,s$
and some nonzero real $t$, the images
$p_{r'}(K_i)+t'p_{s'}(K_j)$ contain one fixed nondegenerate interval
for all real parameters $(r',s',t')$ near $(r,s,t)$.

For a real projectivity $g$, say the contact with $K_i,K_j$ is
**unstable** if arbitrarily close real projectivities $g'$ have
$g'(K_i)\cap K_j=\varnothing$. Treat the pole as mapping to
infinity. Neighborhoods are in the projective matrix group.
This definition includes no contact.

## Theorem

The following are equivalent.

1. (H).
2. For some vertex $i$, all projectivities sufficiently near the
   identity have $g(K_i)\cap K_i\ne\varnothing$.
3. The same holds at **every** vertex. In fact for $g$ sufficiently
   close to the identity, every point of $K_i$ lies within
   $C\|g-\mathrm{id}\|$ of a point $x\in K_i$ with $g(x)\in K_i$.
   Here the norm uses the three coefficients in the chart
   $g(x)=(A x+B)/(1+D x)$.
4. For each compact family of projectivities finite on $J_*$,
   some $u<d$ and $C<\infty$ work for *all* unstable members and
   vertex pairs, giving, for $0<\eta\le R\le1$ and every interval
   $I$ of length $R$,
   $$
    N_\eta\{x\in I\cap K_i:
            \operatorname{dist}(g(x),K_j)\le\eta\}
                       \le C(R/\eta)^u .                      \tag{7}
   $$
   One can even require this only for **disjoint** members.

In particular if (H) fails, in every identity neighborhood and
at every vertex there are disjoint members with tube counts
of order $\eta^{-d}$ along a sequence $\eta\downarrow0$.
A finite negative test on any particular grid does not show this.
The theorem also supplies the link from the
[finite interpolation criteria](../../theory/verified/2026-12-26-projective-returns/README.md)
for displacing a compact set to (H) under the hypotheses just stated.
That independently reviewed result did not adopt this link.

## Proof of 1 implies 3

First, (H) gives a projectively stable contact for
$$
         p_\rho(x)-p_\rho(y)=h_*,\qquad
             x,y\in K_o,\quad \rho=\sqrt2-1,\quad h_*\ne0.     \tag{8}
$$
Here and below an equation means its projectivity from the first
coordinate to the second. To see this, perform the
[transfer construction](../2026-12-21-transfer/README.md)
on the two independent arms. Use connectors from $o$ to $a$
on the first arm, and start at $o$ on the second. Insert runs of
$2m$ ones on the first and $2n$ twos on the second. After them
append connectors and fixed long terminal words chosen from the
two pasts in (H), to reach its given shapes within an arbitrarily
small tolerance. Optional extra loop digits at $a$ and $o$ fix
the required relative sign. For each arm and appended word $U$,
$$
 p_\rho F_U(z)=p_\rho F_U(0)+
       (-1)^{|U|}(d_U+\rho b_U)^{-2} p_{r'}(z),
 \qquad r'=(c_U+\rho a_U)/(d_U+\rho b_U).
$$
The matrices here have entries $(a_U,b_U;c_U,d_U)$.
The ratio of the two positive scales is asymptotic to a fixed
positive constant times
$\lambda_1^{4m}\lambda_2^{-4n}$ in the second-over-first order,
where $\lambda_1=(1+\sqrt5)/2$ and $\lambda_2=1+\sqrt2$.
Diagonalize the two symmetric digit matrices, using positivity
of the leading coefficients. The log ratio of these multipliers
is irrational. Equality of positive powers would give a rational
number in the intersection of the two quadratic fields, impossible
by conjugation. Thus large $m,n$ give the desired open ratio.
This uses density of an irrational rotation. Vary the target
to lie inside the common interval after substitution, avoiding
zero in the original coordinates.

To check *projective* openness, for the equation
$p_r(x)+t p_s(y)=h$ vary $(t,h,s)$ fixing $r$. Its map is
$y=p_s^{-1}((h-p_r(x))/t)$. In the input coordinate $p_r(x)$
this is an invertible affine map followed by $v/(1-sv)$.
The three parameters give local coordinates on the projective
group at these maps. Indeed for the representing matrix the
bottom row plus $s$ times the top row is $(0,1)$ after scaling,
and the top-left entry is nonzero. The pre- and post-compositions
by fixed words are group homeomorphisms. This proves the claim
about (8). By inversion both signs of $h_*$ are available.

Suppose $g_n$ displace $K_i$ and tend to the identity. Write
$\epsilon_n=\|g_n-\mathrm{id}\|\downarrow0$. Along a subsequence
$(g_n(x)-x)/\epsilon_n$ tends in $C^1$ on $J_*$ to a nonzero
polynomial $P(x)$ of degree at most two, by the coefficient formula.
Choose a fixed path $V$ from $i$ to $a$ with
$P(F_V([\overline{1}]_0))\ne0$, writing
$[\overline{1}]_0=[0;1,1,\ldots]$. This is possible since such
eventually constant points are dense and $K_i$ is infinite.
Take a fixed connector $W$ from $a$ to $o$.
For $U_n=V1^{2m}W2^{2l}$ choose $m,l\to\infty$ with
$$
             \epsilon_n d_{U_n}^2
                  \longrightarrow |h_*|/|P(F_V([\overline{1}]_0))|.
$$
Indeed $d_{U_n}^2$ is asymptotic to a positive constant times
$\lambda_1^{4m}\lambda_2^{4l}$. The positive log semigroup can
approximate **every** large number with vanishing error and both
indices large. For each fixed tolerance and lower index bound
take finitely many allowed $m$ giving a net modulo $4\log\lambda_2$,
then use $l$ to reach that tolerance at all sufficiently large
targets. Diagonalize in the tolerance and bound.

Put $c_n=F_{U_n}(0)$ and $\tau=(-1)^{|U_n|}$, a fixed sign.
In the affine coordinate $v=\tau d_{U_n}^2(x-c_n)$, $F_{U_n}$
becomes $p_{r_{U_n}}$, with $r_{U_n}\to\rho$. The conjugated
$g_n$ in this coordinate tends to a translation by $h_*$ or
$-h_*$, since $c_n\to F_V([\overline{1}]_0)$ and the normalized
displacements converge. This is projective convergence as can
also be seen from the images of three distinct finite points.
Thus $F_{U_n}^{-1}g_n F_{U_n}$ tends to one of the stable maps
in (8). A contact in $K_o$ contradicts displacement of $K_i$.

For the quantitative statement in 3, at any point choose a
prefix $U$ stopped when $d_U^{-2}$ first falls below
$M\|g-\mathrm{id}\|$ with a sufficiently large fixed $M$.
The stopped scale is comparable to that threshold. The same
conjugation now gives distance $O(1/M)$ from the identity,
uniformly since $0\le r_U\le1$. There are only finitely many
terminal vertices. A contact inside this cylinder proves 3.
At the identity no stopping is necessary.

## Remaining implications

Clearly 3 implies 2. Given 2 choose both past shapes the same at
that vertex, and $t=-1$. The equation at target zero is identity.
Allowing both shapes, $t$ and the target to vary slightly gives
(H) by continuity. If 3 fails via displacing maps converging to
identity, take $\eta$ equal to a fixed large multiple of coefficient
distance. The entire $K_i$ is in the tube, contradicting 4 and
proving the asserted saturation when (H) fails.

To see 3 implies 4, first note a compactness principle. On a
compact family in the projective group (poles now allowed), no
unstable member $G$ can have $G(K_k)\subset K_l$. Otherwise
$G^{-1}G'$ near the identity, with $G'$ displacing this pair,
would displace $K_k$. Instability is a closed condition. Thus
there are uniform $m$ and $\xi>0$ so that for every unstable
member and vertex pair a whole length-$m$ cylinder on the first
side has image at projective distance at least $\xi$ from the
second set. Use continuity on the projective line, finitely many
neighborhoods, and refine the selected cylinders to a common depth.

Apply this at local scales. In the original compact family finite
on $J_*$, $|g'|$ has positive uniform bounds. For a prefix $U$
on the first side put $L=d_U^{-2}$. Suppose the cylinder contains
points in the tube, and $\eta\le L$. All relevant second points
lie within $O(L)$ of any one of them. On that side stop along
one such point at the first scale below $M L$ with $M$ large
and fixed, or use the empty word if $M L\ge1$. All relevant
second points share this prefix $V$, since a split earlier would
give separation $\gg M L$ by the first-digit gaps and distortion.
Its scale is comparable to $L$.

The maps $G=F_V^{-1} g F_U$ belong to a fixed compact subset of
the group and are unstable for the terminal sets. Instability
follows by restricting displacing approximations. For compactness,
in the two affine coordinates just used subtract $F_U(0),F_V(0)$
and divide by the signed scales. The rescaled $g$ has bounded
values at one relevant pair up to bounded error, and on the
rescaled first interval it has bounded derivatives bounded away
from zero. To make this precise when $L\to0$, the compact family
is finite on a common enlargement of $J_*$, and the coordinate
origin $F_U(0)$ is within $O(L)$ of the pair. Subsequences then
converge to nonsingular affine maps on fixed bounded intervals.
Compose with $p_{r_U}$ and $p_{r_V}^{-1}$, which range over
compact subsets of the group. For $L$ bounded away from zero
there are only finitely many prefix changes.

A tube contact gives projective distance $O(\eta/L)$ from the
second terminal set in the new coordinates, by the same rescaling
and uniform projective Lipschitz bound on $p_{r_V}^{-1}$.
Consequently if $L\ge C_0\eta$ with $C_0$ sufficiently large, one
whole length-$m$ subcylinder of $U$ is missing from the tube.

Finally the regular path law gives every such subcylinder at least
a fixed fraction of the mass of its parent. Thus the retained
child-to-parent mass ratios sum to at most $1-\xi'$ for some
$\xi'>0$. Each nonzero ratio has a common positive lower bound.
Choose $0<v<1$ close enough to 1 that their $v$ powers still sum
to at most 1. Start with prefixes first crossing the scale $R$
and meeting $I$, boundedly many by separation and bounded distortion.
Continue by blocks of $m$ until crossing $C_0\eta$. The total of
the $v$ powers of the masses cannot increase. Each final mass
is $\gg\eta^d$ and each initial one $O(R^d)$, proving (7) with
$u=dv$ by the bounded sizes at stopping.
