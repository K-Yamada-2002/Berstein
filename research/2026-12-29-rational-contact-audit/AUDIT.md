# Rational projective contacts: independent scope and exact finite replay

Owner PR #152 pinned commit
`4e3d4fbc1a8c6598dbc841f9c222935da709b646`,
[research/2026-12-29-rational-contacts](https://github.com/K-Yamada-2002/Berstein/tree/4e3d4fbc1a8c6598dbc841f9c222935da709b646/research/2026-12-29-rational-contacts).
No proof of (H), no new interval of L or M and no Lean claim.

**Finite results independently certified.** All 1,137 primitive rational
matrices M/m² in the R=1/10 max-entry box, 1≤m≤14, have exact contact in
both X and cp35 at their all-2 states. In fact all have contact fibers of
Hausdorff dimension at least 1/2437. The owner's branch solver was used
only as witness producer; all witnesses were materialized and all 14
per-order original witness digests reproduced exactly. An independent
checker uses a separate literal suffix automaton for the 5-word common
sublanguage, a different determinant-box enumeration (b,c,d), elementary
integer convergent recurrences, and exact matrix commutation. It verifies
every entrance and both loops, no imported owner checker.

For all three original negative matrices, both larger languages' exact
full bounded graph is a DAG (not merely a balanced-side search). A new
root research candidate, (96,16;−19,101)/100, is also displacing in both
languages; its determinant 10,000 and entry max displacement 19/100
are exact. Two further root candidates (248,40;−45,257)/256 and
(320,48;−47,321)/324 are also displacing in both models; their
entry-max distances are 45/256 and 4/27 respectively. All six
additional full-graph replays are recorded in supplemental.json.
These only rule out universal contact for a box of radius at least
the relevant distance, not every positive radius.

## 1. Finite integer graph

Let F_d(x)=1/(d+x), F_U a finite prefix Möbius map with matrix U,
bottom-right continuant d_U, bottom-left c_U. On [0,1] its absolute
derivative is between 1/(4d_U²) and 1/d_U². A literal finite suffix graph
records longest suffix among proper prefixes of the forbidden words.
At the all-2 state a word in the common smaller language
131,2132,2312,2313,3132 extends in either larger language: each larger
forbidden word contains at least one of these shorter words (checked
for all 9 and 41 literal bans). Every word here may be preceded by
an infinite string of 2s.

For the contact equation M x=y use coordinates after the two chosen
prefixes U,V, namely H=V^-1 M U, up to sign. Appending a digit changes
H by elementary right multiplication or inverse left multiplication.
Let J=[1/4,4/5], containing every legal ternary tail uniformly in its
interior (two CF steps suffice). A necessary condition for a true
pair is that H_{11}x+H_{12}-y(H_{21}x+H_{22}) has a zero on J².
Its minimum and maximum occur among four corners, so exact integer
or rational sign checks suffice. At a zero the denominator cannot
vanish since H invertible.

Completeness of the finite bound is independent of which order
a solver eventually chooses. For a true pair extend whichever
of U,V has smaller continuant (choose any deterministic tie break).
Their continuant ratio stays between 1/4 and 4. Each column of U
can be written (p,q)=q(x*,1)+(e,0) with 0≤q≤d_U and |e|≤1/d_U.
Indeed the CF determinant identity bounds errors for both numerator
columns by these quantities. Likewise columns of V approximate y*.
An entry of H is up to sign a determinant of a V column and M times
a U column. Their leading terms are parallel because y*=M x*;
the remaining two linear errors and product error are bounded by
4m²(d_V/d_U+d_U/d_V+1/(d_Ud_V))<32m² using |M_ij|≤5m²/4.
Thus every true pair yields an infinite path in the finite graph
of suffix pair and bounded integer H, irrespective of other choices
in the graph. Conversely any infinite path in this finite graph
has both continuants diverging: if one arm stayed fixed, invertibility
of the fixed multipliers and divergence in norm of arbitrarily long
positive-digit CF products would make H unbounded. The exact
determinants controlling the H entries are bounded, divided by
the product continuants tending to infinity, giving the projective
contact equation in the two irrational limit tails.
Hence a reachable cycle is equivalent to contact. The independent
negative checker searches *both* arm options, not merely one
balanced direction, retaining all necessary bounded/corner states.
Topological exhaustion proves no cycle exists.

For positives, exact certificate has entrance words U,V and two
returns (a_i,b_i). At the reached suffix states, both words return
to their respective states and H[a_i]=±[b_i]H. Therefore any infinite
choice sequence of the two returns gives bounded H on completed
blocks and exact incident tails by the determinant argument.
The two returns have different first digit on at least one arm,
so its images of J are disjoint, with positive separation.
The derivative of each corresponding loop is ≥(c+d)^-2, where c,d
are its bottom entries. If (c+d)^2≤2^B on both loops, their equal
weights 2^-n assign each length-n code mass at most the B^-1 power
of its scale (by the lower derivative bound). At the first prefix
scale crossing, overshoot is bounded and disjoint lengths comparable;
a ball meets boundedly many such cylinders. Thus the Hausdorff
dimension lower bound is 1/B. The projectivity is uniformly regular
on the test range, hence the opposite arm has the same dimension.
The independently measured maximum least B over the 1,137
witnesses is 2,437.

## 2. Fixed-radius criterion, without needing quantitative local-gap input

This is the part that most directly tests (H). Use the independently
reviewed [criterion theorem](https://github.com/K-Yamada-2002/Berstein/blob/5c7fb84d517f15ffb31a0a9762f3a78738b4ff47/theory/verified/2026-12-29-boundary-diagonal/criterion-independent.md):
for a strongly connected deterministic CF graph with 1 and 2 loops,
(H) is equivalent to an identity neighborhood of self-contact at
any one vertex. Both graphs here satisfy those hypotheses.

Let C={g∈SL2(R):g(K)∩K≠∅}, locally at the identity. It is closed.
For fixed radius R<1/8, count primitive integral determinant m^4
matrices scaled by m², in B_R={g:max|g_ij-I_ij|≤R}. These are
exactly Γ diag(m^-2,m²) Γ for Γ=SL2(Z), by primitive Smith reduction:
an integral primitive matrix of positive determinant m^4 has Smith
diagonal (1,m^4), and sign adjustments make both change-of-basis
matrices unimodular of determinant +1. Let L_m be the left coset
degree. Distinct top translations mod m^4 give L_m≥m^4.

For compactly supported smooth f one has
```
L_m^-1 ∑_{g in that double coset} f(g)
  = ∫ f dμ + O(m^(-1+o(1)) ||f||_{H²}).
```
This is checked against the primary
[Clozel–Oh–Ullmo Theorem 1.1 and spherical function formula](https://bpb-us-w2.wpmucdn.com/campuspress.yale.edu/dist/5/5177/files/2025/11/hecke.pdf).
In split SL2 the local rank is one and root value has p-adic
absolute value p^(4v_p(m)) (or inverse). The spherical function
on this value is bounded by p^(-2v_p(m))(1+4v_p(m)), and the theorem
takes the square root in rank one. Multiplying gives m^-1 times
a subpower divisor product. Periodize f to Γ\G. The resulting
Sobolev norm is controlled on fixed compact support by bounded
overlap. Right-action derivatives commute with Hecke averages,
so the same bound holds for the mean-subtracted H² norm;
Sobolev evaluation is controlled on the three-dimensional group.
Evaluating at the identity coset yields the displayed sum.
In particular there is weak equidistribution on any fixed box
or smaller coordinate ball (their boundaries have Haar measure zero).

The essential fixed-radius criterion requires only this weak
convergence and is in fact valid for **every resolution h_m→0**,
not just the specific m^(-4/3) in the owner proof. If (H) holds,
choose a closed box contained in the contact neighborhood. Every
exact and every hull test there passes. If (H) fails, for every
fixed R some displacing map lies strictly inside the box,
and since C is closed a closed smaller ball E disjoint from C
has positive Haar measure. By compactness the image/tail-set
distance is uniformly positive on E. Stopped hulls are within
O(h_m) of the actual tails (each viable cylinder contains an
actual tail). Thus every g in E is rejected by both tests for
large m, even if the exact test is replaced by the coarser hulls.
Weak equidistribution gives a positive lower bound for the
sample proportion of E. This applies on *any* unbounded
subsequence of orders. This proves the equivalence as stated,
indeed without needing local-gap error or fine sampling estimates.
No assertion about exact rejection probability convergence is
needed. Finitely many zero-rejection samples cannot establish (H).

## 3. Quantitative density refinement (scope of external dependencies)

I reconstructed the new steps conditional on the previous local
smoothing and gap bounds. In particular a previous proposition
(local.md in 2026-12-28-chambers) supplies, uniformly in the two
smooth slope parameters, an s<1 with sum of lengths^s of
complementary intervals in any length R translation section
O(R^s). The input needs nonzero derivative bounds on both coordinates
and the dimensions summing to >1; the graph conditions and binary
subsystem here satisfy those geometric hypotheses. Its proof uses
the earlier uniform Fourier smoothing and compact-slice restart
lemma, not reproduced in full in this package. The new quantitative
estimate should be read with this antecedent explicitly cited.

Here is the calculation: every gap of length l costs ≤2 min(l,r)
≤2 l^s r^(1-s) in a one-sided exterior r-collar of contact.
In the chart y=A x/(1+D x)+u, transverse translation sections
have uniformly controlled derivative and Jacobian. A matrix
r-change moves values by O(r); integration gives exterior
contact collar volume O(r^(1-s)) on fixed compact boxes.
With stopped hull scale h (overshoot bounded), contact persists
in the hulls under O(h) perturbations, as actual tail points
are uniformly interior of the terminal interval. Conversely
nonempty hull intersection gives true pair within O(h),
made exact by an O(h) translation. Thus C_ch ⊂ A_h ⊂ C_Ch.
Smooth upper and lower approximants at scale h have H² norm
O(h^-2) and volume error O(h^(1-s)), using an enlarged contact
neighborhood even in the lower test and a contracted box.
Hecke bound yields error O(h^(1-s)+m^-1+o(1)h^-2), a power
for h=m^-ρ, 0<ρ<1/2. This argument explicitly avoids assuming
that the boundary of C has measure zero. It gives no analogous
rate for exact point contacts.

For extension beyond ρ=4/3 reconstruct the second moment.
Write n=m^4. For two integral primitive det n matrices A,B
in a fixed compact scaled box with normalized distance ≤h,
let q=gcd(adj(A)B), D=n/q (q divides n from determinants).
P=adj(A)B/q is primitive, det P=D². Write
P=[[D+u,b],[c,D+t-u]], and note |u|,|b|,|c|=O(Dh)
and |t|=O(Dh²) by det(P-DI)=-Dt. For fixed u,t,
bc=Dt+u(t-u), whose nonzero values have at most n^o(1)
divisor pairs; at most two u per t give zero and cost O(1+Dh).
Thus possible P are ≤n^o(1)(1+Dh)(1+Dh²).
Both rows of A lie in lattice vP=0 mod D of index D by
the Smith diagonal. They generate a sublattice of relative index
q; triangular bases count ≤q n^o(1) such sublattices.
For one such lattice, A differs only by boundedly many integral
det-one matrices in the fixed scaled compact set, and B is
determined. Summing over q|n yields ordered pair count
O(n^o(1)(n²h³+n)). This is an actual upper bound on clustering,
not an equidistribution conjecture at arbitrarily small scales.

For E a sample subset whose enlarged balls of radius ch have
total union volume v, integrate the sum of their indicators
normalized by nh³. Its integral is comparable to #E/n,
squared L² norm O(m^o(1)(1+m^-4 h^-3)). Cauchy gives relative
proportion ≤m^o(1) v^1/2 (1+m^-2 h^-3/2). Compare acceptance
at coarse r=m^-1/3 to finer h. Any difference of positive
coarse / negative fine tests has its ch-collar lying outside
C but inside C_O(r), so v=O(r^(1-s)). This gives a power
error whenever ρ≤4/3+e and e<(1-s)/9. The count of too
many successful pairs has enlarged volume O(h^ε) by O(h^-d)
stopped words per arm and integrating each possible pair's O(h)
translation interval. For too few positive pairs, use the
prior compact-slice lemma with Frostman exponent arbitrarily
near 2d−1. At each restart length l, if the height has a kept
slice, at least ≫(l/h)^a product cylinders intersect it (a<2d−1
arbitrarily close). The restart-tree s1-summability makes the
total remaining length after stopping below h^λ at most
O(h^(λ(1-s1))). Choose (1−λ)a>2d−1−ε. This yields the
needed enlarged exceptional volume power after integrating
translation sections; contacts in the enlarged sample retain
all true passing pairs at its center by the same hull-interior
margin. The second moment again gives power-saving exception
probability for e small relative to the obtained volume exponent.
This verifies the algebra and logic of the new fine-resolution
argument, conditional on the earlier uniform compact-slice
input. The test counts are not proof of infinite intersection for
each passing finite hull, nor proof that positive tests occur
with proportion tending to 1.

The shrinking-box observation uses the separate previous
near-diagonal/local-gap measure estimate for these graphs,
μ(B_R\C)=O(R^(3+ω)), not the fixed-radius criterion. On the
refined H¹/H² estimate, use Fourier inversion with split
frequency T: pointwise error ≤T^1/2 ||u||_{H¹}
+T^-1/2 ||u||_{H²}, hence geometric-mean norm bound.
Translation collar volume ≤R^(2+s)h^(1-s);
derivatives of order j of smoothed tests are O(h^-j) supported
on that collar, while ||f||_2=O(R^1.5). Thus normalized
errors O((h/R)^(1-s)+m^-1+o(1) R^(-2+s/2)h^(-1-s/2)).
Taking R=m^-β, h=m^-ρ, β<ρ≤2/3−β, β<1/3,
gives a power-saving rejection upper bound conditional on
the previous near-diagonal/local-gap estimate. For β=1/4,
ρ=5/12 this is the owner's example. Shrinking-radius success
does not prove H.

## 4. Rational contacts near every incident pair

The new construction can use the already reviewed scalar
short-window renewal method (it does not need the two-argument
renewal operator at distinct points). Its premise: primitive
right-resolving CF graph, equal-length grouping two steps for
even loops, strong connectivity and loop 2 (hence primitive
before and after grouping). Naud spectral bound gives for each
small sigma>0 ~B^(2d−sigma) prefix extensions from o in a
relative denominator window B^-sigma and any bounded smooth
offset in the logarithmic denominator; here B=S/d_A and the
offset 2log(L_A(u)L_E(z)/d_A) has uniform derivative and
size by bottom-row ratio. Count from weighted derivative
renewal (weights ~B^-2d, smooth bump width B^-sigma, with
power remainder allowing sufficiently small sigma). Nested
words in these windows can differ in length only by a uniformly
bounded number, so choose a length residue to obtain prefix
freedom. This is a standard consequence of the reviewed scalar
renewal theorem and checks the claimed uniformity in A.

Use W=A D E at o with fixed long binary 2 runs A,E,
and rational point F_W(1/2) in its viable cylinder.
Let m=2L_W(1/2). There are ≫T^(2d−sigma) distinct such
fractions in denominator window. For each given m the reduced
rational numerators have spacing at least 1/m, and lie within
O(T^-2) of the Ahlfors-regular K; at most O(T^d) such
points. Discard classes of <c T^(2d−1) members: O(T^(1−sigma))
possible denominator classes, so at small c at least a fixed
fraction of words remain. Hence ≫T^(d−sigma) integers m
remain, chosen independently of the incident pair.

The common denominator fold P=W1112W^rev is elementary:
if W=[[a,b],[c,d]], v=a+2b, m=c+2d, det W=1 (even length),
then W [[2,5],[3,8]] W^t equals
[[2v²,2vm+1],[2vm−1,2m²]]. The identity on attaching a final
2 gives F_(P2)(z)−F_(P^rev 2)(z−1/m²)=1/m². Binary seams
legal in the graphs (all forbidden factors contain 3, long
2 runs), reversal preserves legality. Repeated same choices
give exact translation contacts in K_o. Distinct W of same
denominator give distinct P and no proper prefix relation
(same d_P); the finite-word images of J are disjoint.
Minimum contraction factor ≥(8m²)^-2 yields dimension
≥(2d−1)/4−o(1) via uniform choices. Both shift signs follow
by interchange. This supplies the same denominator lists for
all incident pairs.

For a compact projective family and incident x,y, use prefixes
through scales m^−epsilon appending bounded connectors to o
and choose parities. Scalar renewal extends to lengths with
continuants m^gamma and m^gamma/sqrt(|g'(x)|), relative power
precision m^-epsilon. This matches value and first derivative
up to O(m^-epsilon). Expand at the fixed tail alpha=[0;2,2,...]:
F_U(alpha+z)=x0+u p_l(z), similarly F_V(alpha+z)=y0+v p_r(z).
Then F_V (alpha+p_t(·−alpha)) F_U^-1(z)
=y0+(v/u)p_((t+r−l)/u)(z−x0); choose t=l−r+uh to match the
remaining projective coefficient h of g. Uniform compactness
of incident maps gives bounds on derivative, denominator,
and t. To approximate the inner map at alpha, choose W
beginning with a long run of 2s of continuant ~m^(2gamma),
ending in four 2s. Its penultimate convergent w=a_W/c_W
satisfies w−alpha=O(m^-4gamma). Choose |t1−t|≤m^-3gamma
with |t1|≥m^-3gamma; apply renewal to control c_W
=m sqrt(|t1|)(1+O(m^-3gamma)) by using the word through
its penultimate digit (fixed terminal suffix 222). Count
≫m^((1−7gamma/2)(2d−sigma)) for sufficiently small
gamma,sigma. This is ≥m^(2d−ν) for the prescribed ν.
Conjugation of translation δ=±1/m² by W equals
w+p_λ(·−w) with λ=−δ det(W)c_W²; choose its sign so
λ≈t1. Approximating w and λ costs O(m^-3gamma) in matrix
norm. Outer U,V norm O(m^gamma) gives O(m^-gamma) error.
All primitive representatives of F_(VW) τδ F_(UW)^−1
are products of the primitive [[m²,±1],[0,m²]]
and integral unimodular matrices, so determinant ±m^4
and primitive content preserved. Distinct W give distinct
fixed points a_W/c_W by unique terminating continued
fractions ending in 2, hence distinct projectivities.
The exact translation fibers lift by the two finite word
maps, preserving positive dimension and staying within the
initial incidence prefixes. This proves the claimed new
rational-projectivity construction conditional on the
documented scalar renewal estimate, with constants uniform
on fixed compact families. The produced maps need not lie
on any prescribed line or subfamily. In particular density
of rational contacts is not density-one rejection nor H.

## Reproduction and scope

`python3 -BS independent_check.py | diff - receipt.json`
reads only the literal bans and gzip witnesses in this directory.
It checks the owner positive certificates and six DAG controls.
`python3 -BS supplemental.py | diff - supplemental.json` tests
three independent additional displacing candidates, strongest R=4/27. The owner producer
was executed on the pinned source with 14 recorded digests,
then separately checked; no claim of independent witness *search*.
The explicit Hecke estimate is verified against its primary source.
The new quantitative refinements are checked conditional on their
listed older analytic inputs; the fixed-radius equivalence and finite
positive/negative tests do not require the stronger local smoothing
antecedent. No priority or spectral gap claim follows.

## Further exact finite experiments by the reviewing team

See [the extension](extension/README.md) for additional independent
contact certificates and independently rejecting DAGs. The new
m=15…25, radius 1/10 population comprises 15,000 contacts (one
verified returning cycle per inverse class), in addition to the
original 1,137 two-loop certificates. Larger radius 1/7 and 1/8
finite solver scans and their cutoffs are explicitly labeled as such.
The strongest verified displacing radius is 4/27, not an assertion
of failure of every positive radius or of a spectral gap.
