# Near 4.1: perturbation guards, capping, and local dimension

Let q = 41/10. Let D be the set of left tails of the **entire** centered
q-witness family described by [the exact chart](complete-fiber.md). The
realization uses only digits 1, 2, 3; denote the associated spectra by
L3 and M3. The finite computations below and the arguments following them give:

1. **Robust prefixes.** A centered Markov witness at height t with
   |t−q| ≤ 10⁻¹⁵ shares twelve initial digits on *each* side with a
   single centered exact-q witness. The guard gives longer collars
   in narrower windows (for example, 14 digits at 10⁻¹⁶, and 20
   digits at 10⁻²²). No assertion is made that one exact witness
   agrees at all lengths when t ≠ q. At |t−q| ≤ 4·10⁻¹² there is a
   ten-digit guard for the algebraic live chart before dominance
   filtering, not an admissible exact-witness assertion.
2. **Safe exact splices.** The set S = q+(D−D) satisfies
   S ∩ [q−18·10⁻¹²,q+18·10⁻¹²] ⊆ L3 ∩ M3. For either one-sided
   neighborhood of q, its intersection with S has Hausdorff dimension
   at least 0.482 and upper box dimension at most 0.496. The refined
   bounds for D are dim_H D ≥ 0.241 and upper box dimension ≤ 0.248.
3. **Off-exact grafts.** The intersection L3 ∩ M3 has Hausdorff
   dimension 1 in *every* one-sided neighborhood of q. There are
   concrete sum-of-Cantor-sets constructions behind this bound.
   They use new tails outside the exact chart. **No Lebesgue measure,
   interval, or spectrum gap follows.**

The last two conclusions are different. Exact q-splicing remains too
thin to fill an interval. Capping leaves room for a full-dimensional
set of off-exact choices; a coverage proof still has to close a
nondegenerate interval.

## 1. A finite guard against leaving the zero-height chart

For the chart state G=[[A,B],[C,D]], use the bilinear residual
E_G(x,y)=(Cx+D)y−(Ax+B), with x,y the true tails at this state. The
initial absolute residual is 10|t−q|. If digit a is appended on the
left then x=1/(a+x'), and the new absolute residual is the old one
multiplied by a+x'. On the right the factor is a+y'. This follows
by multiplying the matrix by the digit matrix on the right or its
adjugate on the left. The primitive normalization changes at most
the sign: unimodular multiplication preserves the gcd 1.

At each legal child transition use the upper greedy hull endpoint
to bound the multiplier. At a child rejected by the exact chart,
0 is outside the interval of E_G on its pair of greedy hulls. Its
distance from 0 is strictly positive and is obtained by the four
corners, since the residual is separately affine in x and y. (A
zero cannot have denominator zero since det G ≠ 0.) For a requested
collar depth n, take states consisting of the exact chart index
and the two emitted lengths saturated at n. Stop successfully when
both lengths have reached n and the exact state is live. Before
stopping, assign each possible move its lower rejection residual
or the descendant guard; divide by the move's amplification upper
bound and take the minimum. A successful stop has infinite threshold.
The reachable nonterminal state graph is acyclic; both implementations
check termination. Sink states are retained until every continuation
must be rejected. Leaving the chart before attaining a live collar
would thus require initial residual at least the calculated root
threshold. This is a lower certificate, not a claim of optimal
physical distance to an off-chart witness.

The 39 necessary bans hold for all centered witnesses in the quoted
windows: their smallest verified excess over q is
8344459/652091608110. To get a collar of an *admissible* exact
witness for n ≥14, the four rejected exact collars force an off-center value
at least q+471636849/465203573950, so no nearby centered witness
can share one of those full collars. All other closed prefixes are
admissible by the exact characterization. For n=12, the live chart
has 96 pairs of initial collars; 94 have an admissible extension.
For the two exceptions a direct lower bound from the visible finite
word is >q+0.0007, which already rules them out. This last check
does not extend to the ten-digit collars, so the weaker ten-digit
result refers only to the unfiltered algebraic chart.

If t∈M in these windows, compactness permits recentering a
near-maximizing orbit sequence and taking a limit to obtain a
centered witness. This uses bounded digits and continuity of each
local Perron function; it does not assume that the original
representative attained its supremum.

## 2. Capping exact tails by paths to the all-2 state

Use the directed graph of 14-letter collars with an edge for each
15-letter window avoiding the 39 words and having a centered
rational upper bound below 4.0999. All bounds use J =
[0.2637,0.7914], which is forward invariant under the three
continued-fraction maps and contains their infinite tails. The graph
is reversal-symmetric. Both outward projections of the 936-state
live exact chart produce 7,926 possible 14-letter factors. Build
outward cap paths by reverse reachability from the all-2 collar.
Every projected factor has a path of length at most 17 to the
all-2 state, including the two factors for which the converse
direction fails. A second implementation reconstructs the
projections from the independently generated Node chart and checks
all proposed cap paths, without trusting the BFS reachability.

The accepted central paths give 168 distinct 14-digit prefixes on
each arm. The smallest adjacent gap between their closed J-hulls
is 2951875/159903773459498352 > 18·10⁻¹² on both arms. If two left
tails differ by at most 18·10⁻¹², so do their complementary right
tails. Therefore their 14-digit collars agree on both sides. Mix
the left tail of the first witness with the right tail of the
second. Around the marked 3 the exact accepted collar still
bounds all competitors through distance seven; farther off-center
windows lie wholly in an original tail. Hence the new marked height
is the Markov value (it is larger than the uniform cap).
For L3, take successively larger symmetric finite pieces of this
splice and connect each outward collar to all 2s using the graph
paths. Concatenate increasing capped copies, reflecting the left
cap as necessary, with long all-2 separators. Every nonmarked
window retains its bound, including all cap seams. The marked
heights tend to the splice height by uniform continued-fraction
contraction. This proves the limsup directly, without invoking
closedness of a restricted spectrum.

## 3. Refined pressure, and why the realized splice family has dimension 0.482–0.496

Restrict to the previously verified 875 states after the acceptable
central collars. For each 24-edge path label its two emitted words
P,Q. Use the weights
`(r(P) r(Q))^(s/2)` with the minimum or maximum derivative
r on J, as appropriate. Sum the weights between corresponding
states. The lower rational weights at exponent 0.241 have a
positive test vector in the 469-state strongly connected component:
the minimum of (Av)_i/v_i is greater than 1.0068. The upper rational
weights at exponent 0.248 on all 875 states have a positive vector
with maximum ratio less than 0.9968. Both inequalities are tested
with integer powers and directed rounding; the displayed decimal
ratios are not used in the proof. For upper box dimension take a
cut at the first weighted cylinder diameter passing epsilon as
in [the grouped-path argument](complete-fiber.md). Using the
positive vector in the stopping tree merely changes its root and
leaf constants. The dimension of D−D is at most twice this upper
box dimension.

For the lower bound we need actual regular Cantor sets, not just a
dimension assertion for the full exact fiber. Perron–Frobenius in
the finite lower component gives a state i and arbitrarily long
return lengths n for which the sum of weights of 24n-edge return
paths grows exponentially. Pigeonhole by left output length (at
most 24n+1 options). A return with words P,Q satisfies
`M_Q G_i = G_i M_P` projectively. Repeating the return gives an
exact pair of fixed points, where the derivatives in the two arms
have equal absolute value by conjugacy. For every Gauss branch the
ratio of largest to smallest derivative on J is at most 4
(use c/d ≤ 1). Thus the minimum left derivative is comparable,
up to an absolute factor, to the geometric mean of the two minima.
It is also at least that factor times the product of the block
weights raised to power 1/s. The pigeonholed family therefore
has sum of minimum left derivatives to the power s strictly
larger than 1 for sufficiently large n. Its left words are
distinct: the left word and G_i uniquely determine the right
Möbius map, equal right lengths determine the right word, and the
chart's deterministic splitter then determines the path. The
fixed-length left words are prefix-free. Their arbitrary
concatenations are allowed returns, giving a regular Gauss Cantor
set of dimension ≥s (in fact >s). The standard conformal pressure
lower bound here follows also from the mass distribution assigning
weights proportional to the minimum derivatives to power s on the
prefix-free full shift.

A fixed admissible path to i and repetitions of one return give
copies K_j ⊂ D of this regular Cantor set of unchanged dimension
and arbitrarily small diameter. The latter copies are smooth
Möbius images. Apply Moreira's dimension formula for arithmetic
sums of regular Cantor sets to K_j and −K_j: Gauss complete-shift
Cantor sets are non-essentially affine, and the property is
preserved by smooth conjugacy. This gives dimension at least
2s=0.482 for K_j−K_j. The difference is symmetric and its center
is one point, so each side has that lower dimension. For j large
the splice capping proof applies throughout. Reference:
[C. G. Moreira, *Geometric properties of the Markov and Lagrange
spectra*, §§2–3, Proposition 1](https://annals.math.princeton.edu/wp-content/uploads/annals-v188-n1-p03-p.pdf).

## 4. Grafts with binary tail freedom

Take any exactly spliced value strictly on the chosen side of q and
within the chosen neighborhood; such values exist by the previous
argument. Keep long prefixes of both its arms, cap them, append 14
further 2s, and then permit all infinite {1,2} tails independently
on both sides. All new windows after the caps are entirely binary
or accounted for by the cap proof. Every nonmarked height thus
stays below 4.0999, while all the new center heights are uniformly
close to the chosen value and inside the same one-sided window.
They are in M3, and in L3 by the same concatenation argument,
cutting in the binary tails and inserting all-2 separators.

The set of centered values in this construction is a translate of the sum of
two Möbius images of the binary Gauss Cantor set. With three
digits per branch, summing the square roots of the minimum
derivatives on J is >1: the exact sum is bounded below by
1019611636484/10¹² from eight words. By strictness and the
conformal pressure bound, the binary Cantor set has dimension >1/2.
The same dimension formula then gives dimension 1 for the
constructed sum on each side. This proof says nothing about its
interior.

## Replay

From this directory run `bash replay-capped-fiber.sh`. The individual checks use Python 3 and Node.js, without Python -O:

    python3 -B robust-fiber.py
    python3 -B collar-gaps.py
    python3 -B pressure-cycle.py
    python3 -B binary-pressure.py
    tmp=$(mktemp -d)
    python3 -B cap-projection.py "$tmp/caps.json"
    node matched-chart.mjs necessary-complete.json empty 1500 "$tmp/chart.json"
    node verify-caps.mjs "$tmp/chart.json" "$tmp/caps.json"
    node verify-robust-fiber.mjs "$tmp/chart.json"

These prove no new interval, no gap, and are not a Lean formalization.
