# Finite integer equations for exact rational marked heights

This is a separate direction from uniform successor tables. It is an
exact *point* procedure and can decide a rational relative exclusion
when search exhausts the reachable graph. It proves no new interior
around these points. The #46 uniform-guard refinement is recorded
separately on main.

Let the height be 3 + u/v. After consuming a prefix on each side,
write the remaining two fractional tails as x,y and track the integer
bilinear relation Axy+Bx+Cy+D=0. The initial vector is (0,v,v,−u)
and the determinant AD−BC is nonzero, with absolute value v².
A digit a on the left changes the vector to (C,D,A+aC,B+aD);
on the right it changes it to (B,A+aB,D,C+aD).
These are just substitution of 1/(a+x) or 1/(a+y).
Normalize the first nonzero entry to be positive. The legal
successors are determined by the two finite avoidance suffixes and,
for a whole-sequence necessary language, the marked core heads until
all crossing windows can already be checked.

**Why the graph is finite and complete at prescribed rational height.**
The proof is for root denominators initially within factor 4 (including
empty/empty, 11/11, and 11/12). A genuine witness admits an interleaving
that advances the smaller current denominator at each step. A digit in
1..3 changes that denominator by a factor at most 4, so the ratio of
denominators d/h stays between 1/4 and 4. Multiplying out
u/v = F_p(x)+F_q(y), let d,h be the bottom-right entries of the two
prefix matrices, c,g their bottom-left entries, and ε_p,ε_q their
determinants. If the real tails satisfy the relation, then
`|D| ≤ v(h/d+d/h)`, using
`F_p(x)−F_p(0)=ε_p x/(d(cx+d))`, and both tails in [0,1].
Specifically
`B=(c/d)D+v ε_p h/d`, `C=(g/h)D+v ε_q d/h`, and
`A=(c/d)(g/h)D+v(ε_p g/d+ε_q c/h)`.
Thus all coefficients have absolute value less than 9v. Any true path
also passes the sign-straddle test at the four corners of
[5/19,19/24]². Its complete infinite balanced path is present in the
finite graph. Rejecting only when exhaustive DFS finds no cycle is
therefore sound. A resource cap is not a negative result.

Conversely, a reachable cycle satisfies the sign-straddle test at all
depths. Every interval-box equation with this test has a zero because a
rectangle is connected and the form is continuous. Both arms advance
infinitely when following the cycle: if only one were advanced, the
unimodular product of its digit matrices would grow, contradicting
bounded coefficients after multiplication by the fixed invertible
bilinear coefficient matrix. The cylinder hulls of the two prefixes
therefore shrink to a legal solution. The program checks both period
strings are nonempty. A separate checker compares the primitive exact
quadratics after the affine substitution and isolates the correct root
using rational hulls. Neither proof relies on floating-point acceptance.

The recorded examples include 4.1, 4.11, 4.125, 4.198, 4.36, and 4.3736.
Independent radius-25 pointwise checks also verify a uniform stricter
rival cap for each listed accepted example. The seam certificate chooses
cut phases on the two periods and nine 2s, verifying all finite windows
that touch the separator. Increasing the cut lengths by multiples of
their periods therefore proves the same rational belongs to both L and
M. A rejected pointwise guard does not disprove membership; it rejects
the constructed pair. The case 4.18000 from the initial relaxed chart was
not above its uniform chart cap and is not used here.

The negative control 4.2007374 is excluded in just the 131,132,231
root-11/11 product (913 reachable states); it is inside that chart's
previously independently excluded slit, and is **not** a classical gap.
In the classical necessary-language test, only certified lower
comparisons add forbidden words. Against an actual rival, add the
shortest observed centered window whose exact lower height already
exceeds the target and restart. This can identify guarded positive
examples, including both sides of 4.1. The listed small denominator
tests do not certify any interval. Large-denominator relaxations at
4.10000082 and the known negative control 4.08050003 hit a state cap.
The measured unknowns must not be read as positive or negative.

A separate sufficient-language pilot uses *upper* comparisons instead:
keep allowed windows only if every possible continuation is below the
guard and ban any ambiguous leaf at the depth limit. At 4.0999, radius
five gives 47 minimal bans and 168 reachable proper-prefix contexts.
It preserves the constructive point with outward radius-ten arms
1211213212 / 2111213313. This pilot does not provide a closed interval
table; a positive point uses its separately checked physical and seam
guards.

## Replay

With Python 3, run `python3 audit_rational_lasso.py exact-points.ndjson`
and `python3 point_guard.py exact-points.ndjson 25`. To regenerate the
small relative negative control run
`python3 rational_cf_product.py 4.2007374 131,132,231 11/11 1000000`.
The optional SciPy BFS/SCC search for shorter witnesses is discovery
only and capped for two medium-denominator positives.
