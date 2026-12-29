# Boundary fibers: independent analytical reduction

Pinned source: 49f613632e683515bd2482cfe814959d6668513c. The
exact finite input below is the simultaneous cut, not a sampling
of generic coefficients. Its parent strict projective recurrence is
already adopted in the upstream theory. This file explains why
those finite inputs suffice; the independent graph checker verifies
the relevant graph assumptions and global ceiling.

## Finite inputs and completeness

Consider the three-ban graph (1313,3131,21312), ten states. For
an allowed future K_i, and a legal past shape r, normalize the
equation A p_r(x)+B p_s(y)=h after increasing rational charts
C_i and C_j and reflection of the second variable. Write it as

    alpha p_k(X)+beta p_l(Y)=Z, alpha,beta>0, alpha+beta=1;
    PX+QY+GXY=Z,
    P=alpha-kZ, Q=beta-lZ, G=Pl+Qk+Zkl.

The normalization follows by substituting x=(dX-b)/(a-cX)
for chart C_i(x)=(ax+b)/(cx+d), where k=(dr-c)/(a-br).
All denominators are positive in the relevant domains. Past
shapes must be computed on incoming edges read backwards;
future bounds are computed on outgoing edges. Each CF digit
reverses order. The finite bounds script encloses both extrema
independently, using interval endpoints and outward rounding
for 75 iterations. It establishes the two chart ends within
10^-9 of ±.5, all child spans >.041, |k|<.015,
|k|<.991 rho_i where rho_i is the table radius, and analogous
for l after reflection.

If physical weighted spans W1,W2 satisfy min≥.032 max,
the normalized coefficient-to-span factors are .999 to
1.001 (exact difference identity for p_k). Then alpha,beta>.0308,
|Z|<.505, D=P+Q between .984 and 1.016, and P/D,Q/D>.018.
Moreover |G|<P rho_j+Q rho_i, by the triangle inequality and
.991(1+.505*.015/.984)<1. In the signed chart the left side
is increasing separately, so a contact guarantees a diagonal
root t in (-.5000001,.5000001). The finite domain after ordering
P≥Q is therefore described by Q/D∈(.018,.500001), strict
G bounds, and diagonal height between the two extreme
diagonal evaluations. It is enclosed by the base polytope
with eight vertices (normalize D=1: constraints linear in
Q, then G, then Z). A read of one digit on the first arm
preserves balance: W1>W2/1.05 and each child span is >.038 W1,
so the smaller child still exceeds .032 W2; if the other span
was already the smaller one, it remains ≥.032 of the reduced W1.

The finite checker follows the most costly live node and
tests every nonempty active subset of its outgoing digits and
both possible child orders, independently of whether the
omitted digits could also contain contacts. It imposes all
requirements on the SAME root coefficient tuple using invertible
linear substitutions, not separately on each potential branch.
At each stage the requirements are the closure of the physical
domain and complementary closed strips outside the original
closed successful cells. This exhausts all actual branches.

Why is ignoring lower-dimensional fragments safe? Fix a proposed
counterexample's first 53 expansion decisions and the chosen
orders, even at ties. Their simultaneous requirements are
strict physical bounds and nonmembership in a finite set of
closed successful cells. The strip extension to .500001 permits
a neighborhood of a canonical tie; both child orders are
explicitly available. Thus they survive simultaneous small
perturbations of the root coefficients. The finite clipping
planes have nonzero defining functionals under all invertible
substitutions; choose a perturbation avoiding them. It may
no longer come from real contacts, but the checker overcounts
and it follows the exact same discrete decisions. Consequently
the full-dimensional traversal certifies all possible such
decisions, including original ties and lower-dimensional
physical configurations. The cost depends only on those decisions.

The cost bound exponent is 11/50=.22 on scale Delta=1/(d_U d_V),
with potential between 100 and 118. The integer multipliers are
upper rounded using lower past-shape bounds, then rounding
each telescoping potential update upward. Terminal cost
.999990903961 and maximum depth 53 give strict contraction at
s=.2199999: the worst possible increase is 4^(53/10^7),
whose product with the stated terminal cost is less than one
by log4<1.4 and exp x≤1/(1-x). All needed inequalities
are also checked exactly in independent_graph.py.

## Why the cut transfers to actual small nonlinear rectangles

The local statement is uniform in a sufficiently small
C^{1+gamma} neighborhood of the CF digit maps and C^1 compact
family of height functions with both partials bounded away
from zero; a height error of sufficiently small Lipschitz
seminorm is also allowed. For a prefix U and a derivative
evaluated at z_*=1/2, use

    L_U=sqrt(|g_U'(z_*)|)(1+r_U z_*), Delta=L_U L_V.

Uniform normalized distortion comparison follows from summing
log derivative ratios for a composed word. The terms belonging
to at least n remaining letters have total O(theta^{n gamma})
because all maps contract uniformly, and for each fixed n
the last n terms converge uniformly to the CF terms as
the maps tend to the reference maps. Thus in C^1 the map
on its raw domain is equal to its value at z_* plus
sgn(g_U') L_U² times (p_{r_U}(z)-p_{r_U}(z_*)), with
error o(L_U²), uniform in U. Also L_{Ud}/L_U =
1/(d+r_U)+o(1), by the chain rule. Coded hull spans
are comparable to L_U², uniformly in the perturbation.

Work in a small ball with the two signed height gradients
lambda_1,lambda_2 fixed at one point of the ball. A model
uses the two normalized CF terms with these coefficients,
and the exact base value of the height difference. At all
balanced descendant rectangles the model error relative
to scale is o(1), as the window and perturbation shrink.
This follows by uniform continuity of the gradient and
the same distortion comparison. In particular the error
estimate does not depend on a depth-specific convergence rate.

If a model converges to a successful original closed cell,
then it can be continued to a true contact, even for a
height perturbation b with supremum norm ≤c r and Lipschitz
seminorm ≤c, provided r/Delta and c are sufficiently small.
Indeed the strict recurrence provides enlarged cells
containing the original cells with uniform margin. In these
enlargements determinant over norm squared has a positive
lower bound. The model determinant magnitude is comparable
to L_U² L_V², and norm comparable to L_U²+L_V² plus the
absolute base value. Thus spans remain comparable and the
constant term is controlled during descent. One chosen legal
move sends the current enlarged cell into an original cell.
The recalculated model differs from the exact pullback by
o(1) after normalization: the actual perturbed maps are
close C^1, the common denominators transform identically
by the digit matrix identity, and bilinear cleared coefficients
are determined by four corner values. A fixed positive lower
norm ratio follows from finitely many invertible substitutions.
Hence the recalculated model again lies in the enlargement.
At least one prefix grows, and comparable scales imply both
must grow. The bases converge to a point of the product
and their height difference tends to zero. No accumulated
linearization error is used: the model is recalculated at
every step.

Conversely, suppose a particular allowed error b makes the
height missing throughout an enlarged window. Consider
active rectangles meeting the unperturbed tube of width r,
and split as in the finite rule. There exist uniform small
window/perturbation constants and K0 such that for active
balanced Delta≥K0 r there is a cut of depth ≤53 with
mass-cost contraction at s. To prove this, suppose not and
take a sequence with all tolerances tending to zero and
r/Delta→0. Normalize root models, whose constant terms
are bounded by a tube point. Both prefixes are arbitrarily
long, so limiting shapes are legal pasts. Pass to a
subsequence with the finite discrete choices fixed and all
models convergent to their exact substitutions from the
same root model. Every active descendant contains a limiting
exact contact because its scale remains comparable to the
root scale at bounded depth. The balances persist: the
single-digit span bound has strict margin even with perturbed
maps, and the other inequality follows from exact inclusion
of hulls. No limiting active model can lie in an original
closed cell, since the entrance survival would contradict the
chosen b. The exact simultaneous cut therefore covers all
frozen active choices and contracts cost strictly at s in
the limit, hence also in late actual members. Contradiction.

Start by independently stopping both initial weighted spans
below R. For small R stop parents are long, and the one-digit
span ratio stays >.035, giving balance. By separation the
number of such stopped hulls meeting an R-ball is bounded:
they have comparable sizes and pairwise disjoint hulls.
Their entire raw domains lie in the enlarged ball, so
the chosen missing-height perturbation applies throughout.
Now iterate the strict cut until Delta<K0 r. Each branch
stops, with scales comparable to r by the bounded depth
and min contraction ratio. The bounded potential and cut
contraction give at most C(R/r)^s leaves, each of diameter
O(r). This proves the tube estimate

    N_r(D∩K∩{|h-t|≤r}) ≤ C(R/r)^s

unless every allowed perturbation b has an exact contact
in the enlarged ball. It extends to R≤1 by boundedly
many fixed-radius windows (for r large the estimate is
trivial). At a boundary or removable level, choose an
arbitrarily small perturbation of height removing it;
that rules out the first alternative at every local scale.
Consequently the level fiber has Assouad dimension ≤s,
and the union over all removable levels has Assouad
dimension ≤1+s by choosing an r-net of those heights in
the O(R) height image of each ball and applying the tube
bound at each chosen height.

## Concrete but deliberately weaker mobility at rational q

Use the independently audited rational-fiber data at
q=4.1 and q=4.3: the full marked equality arm fibers have
Ahlfors dimensions >.244 and >.316 respectively, and
noncentral heights are ≤4.099131 and <4.29999 respectively.
Here the regularity is for the full equality-pair graph;
if the uniform all-component claim has not been adopted,
the argument applies individually to every equality pair
in one of the verified regular components.

Every such bi-infinite word avoids the three banned factors:
a 1313 or 3131 forces a 3 height at least
3+5/9+13/17>4.3, and a 21312 forces
3+2*9/13>4.3. The first two inequalities also cover
the reverse word. Thus each marked pair lies in a
product of legal tails. Fixing any finite initial strings
on both arms preserves the regular local covering bounds
around the given pair; account for the fixed prefix by
a bi-Lipschitz map when applying the local theorem to
the terminal sets. The central height function is smooth
with nonzero partials on these domains.

The regular fiber has local covering numbers at least
c(R/r)^delta for delta>s. For a fixed sufficiently small
ratio r/R this exceeds the bound in alternative 2.
Therefore every allowed height shift of size ≤c'r is
realized inside the enlarged R-ball. This gives both
signs and a genuine local band of central heights, not
merely density of other values. The constants may depend
on fixed prefix lengths and regularity data. With a fixed
four-digit conditioning, one can then take R small enough
to preserve any specified first N digits on each arm.
The CF inverse prefix derivative is bounded by O(Q_N²)
on those common cylinders. Thus every competitor among
the first N positions changes by O(R Q_N²); choosing R
≤c Q_N^-2 preserves the strict slack of the original
equality fiber. Alternatively use continuity at these
finitely many sites without a uniform rate.

The independent graph checker yields the exact global
ceiling 6sqrt(1495)/53 for all three-ban bi-infinite paths:
the only maximizing central-3 edges have the periodic
arm pair 11131213 and 12131113 in either order. Greedy
alternating digit selection on the forward graph and
reverse subset graph yields the maxima. At 100 digits
all other edges are strictly separated by exact fraction
enclosures, and the two maximizing streams are verified
to repeat using finite subset/parity recurrences. Their
matrices have (a,b,c,d)=(34,127,53,198) and
(39,142,53,193), yielding the same discriminant 53820
and the stated sum. At non-3 centers the bound is
2+2*.82=3.64. For mobility preserve the center crossing
of the three bans by retaining the first four digits
on each side. Then all other competitors, near or remote,
respect the global ceiling.

This is a local interval result for central heights with
finitely many guarded competitors. It does not show
membership in M or L at the varied height because remote
positions can have larger heights. In particular it is
NOT a proof of interiority at 4.1 or 4.3. We do not import
the sharper secondary competitor bound or claimed uniform
Q_N^-4 radius without a separate audit of their gap inputs.

The sharper all-point mobility is now covered independently in
[marked-independent.md](marked-independent.md) using the successfully
reconstructed marked graph, direct pressure residual tests, and
root-avoidance checks. This earlier weaker argument remains a
standalone explanation of the local-alternative mechanism.
