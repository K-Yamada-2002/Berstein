# Second pass: geometric and linear-certificate alternatives

This note records methods and limited controls, not additional certified
spectral inclusion. The certified endpoint bound on main is unchanged.

## Exact rational-function Bernstein bounds for endpoint differences

The anchor-normalized difference at shape r is
(1+r a)^2 sum_j c_j x_j/(1+r x_j), with orientation absorbed in the
signed coefficients c_j. Combine identical endpoint IDs first. A
pointwise lower bound uses the lower bound on x_j for positive c_j and
the upper bound for negative c_j, since x/(1+r x) is increasing.
Choose each of the two anchor endpoints for a and take the lower result;
the true square is between them, regardless of the sign of the sum.
After a common positive denominator, lift numerator and denominator
to the same Bernstein degree on the shape interval. If all denominator
coefficients are positive then their pointwise ratio is a convex
combination of the coefficient ratios. Taking the minimum ratio is
sound. Use outward checked dyadics for the C++ trial; the independent
Fraction implementation checked 2,100 cases including sign changes and
repeated endpoint terms. Comparison with the existing transport bound
takes their maximum, so no originally certified inequality is lost.

On the same input and demands, 2,300 collar cell visits used 103,237
fallback attempts and recovered 32,331 comparisons that the transport
bound did not certify, fewer unsettled dependencies (17,942 vs
18,567). On the three-word chart, 445,322 attempts recovered 143,187
comparisons; unsettled dependencies went up (30,414 vs 29,981), while
fewer encountered rows were eliminated. These are changed traversal
paths, not matched individual row successes. All original roots in the
collar and 10/12 in the three-word chart remained as before; no scope
closed. Do not automatically spend the extra arithmetic on every
candidate. For a later targeted trial, collect actual frontier knots
where the improved bound changes reachable dependency chains.

## One-rival clipping for exact outer exclusions

For marked height t=3+x+y and right rival j, with p/q representing
[3;a_1,...,a_(j-1)], the rival height is t/(U |V|), where
U=qx+p, V=q(3+y)-p, U+V=q t. The sign of V is positive for odd j
and negative for even j. Therefore a necessary condition is U|V|>=1
for at least one point of the clipped target slab. For V>=0 the
maximum uses the largest feasible U+V, and then the feasible U
nearest half that sum. For V<=0 the objective increases with U and
decreases with V, so use U_max, V_min if feasible, otherwise the
nearest slab boundary. The implementation compares A*B>=D^2 by a
ceil division to avoid multiplying enormous integers.

Independent point and polygon tests: 5,400 exact Perron height
identities and 24,000 exact comparisons of the formula against
piecewise quadratic polygon-edge maxima. The known 4.08050003
exclusion control still empties. Seven new windows yield no true
gap at the completed depths. The filter does remove additional boxes
in several windows, but only a small fraction on these broad scans.

## A linear cone certificate for repeated tail selection

Represent a residual target by B(x,y)=Axy+Bx+Cy+D, and represent
the four coefficients as a ray. Start from (0,1,1,3-t).
A word on either arm acts by an **integer linear** map on the four
coefficients, clearing only positive denominators. This is the same
algebra as the rational lasso search, but it can describe an entire
interval of real t. A finite family of convex polyhedral cones is
provisionally viable if the linear form has opposite signs at two
fixed rational residual-box corners on every ray of each cone.
These signs guarantee a zero of the relation in the box, not
membership in a Cantor set. Recursion is essential.

An exact successor certificate partitions each source simplicial cone
by repeated edge midpoint bisections. At a leaf, give legal prefix
extensions and a destination cone. Check image containment on the
finitely many extreme rays by nonnegative exact ray weights. An edge
split genuinely covers all conic combinations: compare the weights of
the two bisected rays and replace their shared part by twice the
midpoint. The entire procedure uses linear algebra, integer digit
maps, and nonnegativity, with no ratio-bin rounding.

One arm may advance alone. For each cone require that every pairwise
polar term A_i D_j + A_j D_i − B_i C_j − B_j C_i has the same strict
sign. Expanding the determinant by nonnegative ray weights then
bounds its magnitude below by a positive constant times the square
of the sum of weights. The determinant magnitude is invariant under
the unimodular digit maps, so the unnormalized coefficient vector
stays bounded. If one arm stopped advancing while the other grew,
the product of its positive continued-fraction matrices would be
unbounded; multiplying by the inverse of the other fixed factors
contradicts bounded coefficients. Thus both prefix lengths tend to
infinity. Their cylinder diameters go to zero, and the box roots
supply the desired limiting equality. This does not prove the guard
or Lagrange seams: verify those separately as always.

The prototype checks a finite two-child split for the actual W13
root 111321/121331 over about [4.3736375207,4.3736409285]; neither chosen
child covers both extreme values even at the coarse residual hull.
Only one step, not an interval certificate. A separate closed
one-point control t=4 alternates one-sided moves with a verified
determinant condition. It rejects wrong destinations and a cone
containing opposite rays. It is not evidence of a new interval.
