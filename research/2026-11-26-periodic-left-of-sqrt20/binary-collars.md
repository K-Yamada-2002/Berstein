# A dimension-one set just below √20 from two independent binary tails

Write C₂ for the complete continued-fraction Cantor set on digits
{1,2}, and let F(x)=[0;1,2,1,3+x]=(3x+11)/(4x+15).
For every integer n≥0,

    S_n = 3 + F^n(C₂) + F^n(C₂) ⊂ L₃ ∩ M₃ ∩ (−∞,√20).

Every S_n has Hausdorff dimension 1 and converges to {√20} in
Hausdorff distance. Thus every left neighborhood of √20 contains
a dimension-one set of common ternary values. No Lebesgue measure
or interval claim follows.

## All-position guard with a uniform, strictly maximizing center

Take the symmetric 3-centered block whose two outward arms are
(1213)^n. Continue the two arms by arbitrary, independent
binary tails x,y∈C₂. This word is ternary and avoids 313.
The distinguished height is 3+F^n(x)+F^n(y). Every other 3 lies
k blocks away, 1≤k≤n. Its arms have n−k copies of 1213 on the
shorter side and n+k copies on the longer side. All digits 1 or 2
have height ≤3.6 since [1/4,4/5] is invariant for ternary tails.

Let a=(√20−3)/2 be the attracting fixed point of F. The interval
I=[365/1000,733/1000] is invariant for both binary branches;
therefore C₂⊂I, with max I < a. Write d_n(z)=a−F^n(z)>0.
The map F is increasing and has derivative ≤1/225 on [0,1],
so d_(n−1)(z)≥225 d_n(z) for n≥1. If the bottom row of the
matrix of F^n is (c,d), then

    d_n(z) = (a−z) / ((ca+d)(cz+d)).

Here 0≤c/d≤1/3 (for n≥1 the last digit of the full word is 3;
for n=0 the ratio is zero). For x,y∈I and 0.736<a<0.737 this
gives d_n(y)/d_n(x)<150 uniformly. At any other 3 the deficit
from √20 from the shorter side alone exceeds the sum of the
two deficits at the distinguished 3. The center is therefore
strictly higher. Its height is also >3.6 because F is increasing
and F^n(z)≥z for z∈I below a. This proves the Markov claim
on the whole product, without selecting a special pair x,y.

For Lagrange membership take longer and longer finite binary
collars of the same bi-infinite witness, separate the copies by
all 2s, and let the collar lengths tend to infinity. All 3s are
in exact copies of the fixed finite center block. There are only
2n+1 phases in each copy; at each phase both tails converge
uniformly to those of the original witness by continued-fraction
contraction. Every other position is a 1 or 2. Their limsup
cannot exceed the distinguished value, which occurs as the
limit of the copied centers. This proves the Lagrange claim.

## Dimension and a limiting arithmetic sum

For the three-digit binary inverse branches, the sum of their
minimum derivative square roots on I is >1. The branches are
disjoint on I and contract, so lower-derivative pressure at
exponent 1/2 proves HD(C₂)>1/2. The exact rational check is in
the replay. C₂ is non-essentially affine by Proposition 1 of
[Moreira, Annals 2018](https://annals.math.princeton.edu/wp-content/uploads/annals-v188-n1-p03-p.pdf),
and F^n gives a smooth dynamical conjugacy on its image.
Use the arithmetic-sum theorem of §2 on these two smoothly
conjugate Cantor sets to obtain HD(S_n)=1.

Let b=(-3−√20)/2 be the other fixed point, r=9+4√5, and
P(x)=(a−x)/(x−b). Direct substitution gives P(F(x))=r^−2 P(x).
Consequently the rescaled left deficits

    r^(2n) (√20−S_n)

converge in Hausdorff distance to √20 [P(C₂)+P(C₂)]; inside
the square brackets is the Minkowski sum. The error is O(r^−2n),
since each scaled single-tail deficit is exactly
√20 P(x)/(1+r^−2n P(x)) and P is bounded on I. Uniform
convergence on the compact product proves the set convergence.
A certified interval in a finite S_n would give a new interior
component below √20. Neither local dimension nor Hausdorff
convergence alone proves such an interval.

## Exact check

Run `python3 -B binary-collars.py` for the invariant interval,
cross-ratio constants, the central-margin inequality and
the pressure estimate. The all-n comparison and limiting formula
are analytic; the finite replay is not a search for closure.
