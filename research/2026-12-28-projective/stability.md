# Persistence for nonlinear digit maps and a perturbed observable

Write $B=6\sqrt{1495}/53$ and $\beta=5/2+7\sqrt3/6$.
This consequence of the [strict recurrence](cover.md) concerns an
ordinary interval of levels in the interior of the range established
[here](README.md). All words use the ternary alphabet.

**Theorem.** Fix $0<\alpha\le 1$ and a compact interval
$I\subset(B,\beta)$. On $J_*=[6/25,41/50]$ let each of two families
$g_d^-,g_d^+$ be sufficiently close to $F_d$ in $C^{1+\alpha}$
(first derivative Hölder of exponent $\alpha$). At position $i$ let
$x_i$ be the limit of the outward compositions $g_{a_{i-1}}^-
\circ g_{a_{i-2}}^-\circ\cdots$, and $y_i$ the corresponding right
limit using $g^+$. Replace the height by $h_{a_i}(x_i,y_i)$, where
$h_d(x,y)-(d+x+y)$ is sufficiently small in supremum norm and
Lipschitz seminorm on $J_*^2$. Then the sets of suprema and forward
limsups for these perturbed heights both contain $I$. The supremum
can still be attained at a central 3 with both arms avoiding the
same three forbidden words.

The permitted size may depend on $I,\alpha$. No assertion about the
two boundary levels under perturbation is needed. The perturbation
of each digit map may be independent of the others. Small $C^1$
perturbations of the height functions are included.

## Uniform distortion comparison

The unperturbed maps send $J_*$ strictly inside itself, reverse
orientation and have absolute derivative bounded away from 0 and 1.
Keep uniform bounds $0<\mu\le |g_d'|\le\theta<1$ and a uniform
Hölder bound on $\log|g_d'|$. Fix $z_*=1/2$. For any finite prefix
$u$, on either arm, let $g_u$ be its composition and put

$$
b_u(z)=\frac{F_u(z)-F_u(z_*)}{F'_u(z_*)}
      =(z-z_*)\frac{1+r_u z_*}{1+r_u z},
\qquad r_u=c/d\in[0,1],
$$

where $(c,d)$ is the lower matrix row of $F_u$. The empty prefix
is allowed. Uniformly over all prefixes,

$$
\left\|\frac{g_u-g_u(z_*)}{g'_u(z_*)}-b_u\right\|_{C^1(J_*)}=o(1)
$$

as perturbations tend to zero. Indeed, in the logarithm of
$|g'_u(z)/g'_u(z_*)|$, the difference of the two terms from a digit
with $j$ digits to its right is bounded by $C\theta^{\alpha j}$.
The sum with $j\ge N$ is uniformly small, and the last $N$ digits
give uniform convergence by continuity for a finite set of words.
The identical estimate holds for the reference maps. Exponentiate
the bounded sums and integrate from $z_*$ to get the assertion.

## Replacing the equation at every step

For prefixes $u,v$ and target $T$ consider the function
$h_3(g_u(z),g_v(w))-T$, keeping track of the physical arms whenever
the current coordinates have been exchanged. Use the following
rational approximation, recalculated after each step,

$$
A+D b_u(z)+E b_v(w),\qquad
D=g'_u(z_*),\quad E=g'_v(z_*),\quad
A=h_3(g_u(z_*),g_v(z_*))-T.
$$

The uniform error is $o(|D|+|E|)$ by the distortion estimate and
the small Lipschitz seminorm. Clear the two positive denominators
$(1+r_u z)(1+r_v w)$ to get a bilinear matrix $M$. Uniformly,

$$
\|M\|\asymp |A|+|D|+|E|,\qquad
|\det M|\asymp |DE|.
$$

For the norm, the linear map in $A,D,E$ is injective for each pair
$r_u,r_v$ by evaluating at $(z_*,z_*)$ and varying one variable.
Use compactness of $[0,1]^2$. For the determinant, use the two
bases $1+rz,(z-z_*)(1+rz_*)$ in the two variables. Each change of
basis has determinant of absolute value $(1+rz_*)^2$.
All chart changes are from a finite invertible list.

Regard the matrix projectively, allowing any common nonzero scalar.
In an enlarged cell, $|\det M|/\|M\|^2$ is bounded below by a fixed
positive constant by the determinant bound in [the proof](cover.md).
It follows that $|D|\asymp |E|$ and $|A|=O(|D|+|E|)$ there.
An exact reference step chosen from this approximation puts its
pullback in an original cell. We claim the **new** approximation
belongs to the corresponding enlarged cell for all small enough
perturbations.

Indeed, for the step $a,b$, substitute $F_a,F_b$ in the current
approximation. Compare the result to the new approximation for
$ua,vb$ at the same raw coordinates. Both approximate the new true
function to $o(|D|+|E|)$. For the old one this uses
$\|g_a-F_a\|_\infty+\|g_b-F_b\|_\infty=o(1)$ for a finite list and
the uniform Lipschitz bounds $O(|D|),O(|E|)$ on the two prefix maps.
For the new one use $|g'_{ua}(z_*)|=O(|D|)$ and the analogue on the
other arm. The cleared denominators agree up to positive scalar
factors. For example,

$$
(1+r_u F_a(z))(c_a z+d_a)
=(d_a+r_u b_a)(1+r_{ua}z),
$$

where $b_a$ denotes the **upper-right matrix entry** here, and
$(c_a,d_a)$ the lower row of $F_a$. These scalar factors and their
inverses are uniformly bounded. After multiplication by the common
denominators the coefficient error is still $o(|D|+|E|)$, since four
corner values determine a bilinear polynomial by a fixed linear
map. The exact pullback has norm bounded below by a constant times
$|D|+|E|$ by invertibility of the finite set of step matrices.
Thus the projective error is uniformly $o(1)$. Every original cell
is compactly contained in its enlargement in this projective chart,
including at the cut $Q=1/2$. The claim follows for all iterations
with a single perturbation bound.

At least one prefix length tends to infinity. Comparability of
$|D|,|E|$ and the bounds $\mu,\theta$ force both to tend to infinity,
so $A\to0$. The limiting infinite tails have perturbed height exactly
$T$. Recomputing the approximation was essential here. Simply adding
a fixed error at each normalized iteration would not give this result.

## Entry and remaining positions

At zero perturbation the approximation at any entry is exact.
The 34 [ordinary entries](roots.txt) and the lower two families of
[periodic insertions](annuli.md) cover $I$ with strict overlap.
Only finitely many insertions are needed since $\max I<\beta$.
At every target in $I$ one can choose an entry in an original
cell with **strict** competitor bound. Equality with the periodic
background is avoided by $\min I>B$. For the distance-two competitor
in the inserted entries the comparison is strict on the product of
compact tail intervals. The bounds apply to every legal extension,
including the permitted padding used to glue blocks.

Choose finitely many closed target subintervals covering $I$ inside
these entry ranges and with positive margins above the respective
competitor bounds. Equivalently, use compactness after shrinking
the covering open intervals about each target. For this finite
collection the first approximations remain in enlarged cells by
continuity. The perturbed height functions on **all sequences** converge
uniformly to the original ones, by the contraction bound on $J_*$
and uniform convergence of the six maps and three observables.
Hence all those noncentral margins remain positive.

For the limsup retain longer and longer parts of the two perturbed
solution arms, join to 2's by the same legal padding, and separate
successive blocks by longer and longer runs of 2's. Every noncentral
position can be compared to an isolated padded block with agreement
to a radius tending to infinity, or to the all-2 sequence. Uniform
contraction makes the discrepancy tend to zero. The marked values
converge to $T$, so the limsup is $T$ as asserted.
