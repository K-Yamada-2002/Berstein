# Proof of signed rational neighborhoods by one-argument renewal

This is a scoped reconstruction of source
`7cc4d21d98fc67d9bc76c3eaec28ca7e70615a50:research/2026-12-29-heights`.
All finite hypotheses below refer either to the main's already verified
rational-pair data or to the separate exact replay in this directory.
No assumption about the conjecture, derivative of d, or other pending
analytic proposals is used.

## 1. Finite input and two-armed identities

For a CF word w let M_w be the integer matrix obtained by multiplying
the digit matrices (0,1;1,j) in reading order; write F_w for its
fractional transformation, Q_w for its bottom-right entry, and
ell_w=Q_w^(-2). Define r_w=c_w/Q_w and x_w=b_w/Q_w from the other
matrix entries. For t in [0,1],

    |F_w'(t)| = ell_w/(1+r_w t)^2,
    ell_{uv} = ell_v |F_u'(x_v)|,
    M_{w*}=M_w^T,

where * means reversal. In particular ell_w/4 <= |F_w'| <= ell_w,
ell_w <= 2^(1-|w|), and for a fixed finite suffix its scale is reduced
by bounded factors.

For each base q=4+p/n in lowest terms, the independently read table
(after the 21 explicitly recorded replacements) has an exact
two-armed certificate: outward stems u,v and paired return words
(a,b),(c,d), with a,c having different first digits. Put
C=(-n,n+p;0,n). If J_0=M_u^{-1} C M_v, the two identities
M_a J_0=J_0 M_b, M_c J_0=J_0 M_d hold exactly. The absolute
determinants are n^2 for J_0 and 1 for each word matrix; matching
return-word parities follow. Hence every common infinite code after
the two stems gives fractional values whose sum is q−3. To justify
this independently of graph dynamics, the paired periodic code has
corresponding dominant fixed eigenlines by the intertwining; use
squares if needed. Periodic repetitions of longer and longer
prefixes of an arbitrary code converge to its two tails by uniform
CF contraction.

The primary labels a,c have disjoint cylinders, and their minimum
derivatives on the invariant interval J=[5/19,19/24] are at least
(c_a+Q_a)^(-2), (c_c+Q_c)^(-2). The exact product
(c_a+Q_a)(c_c+Q_c)<2^50 holds in every row. Thus the sum of the
1/50-powers of the two minimum derivatives is greater than one
by AM–GM. The dimension delta_q of their compact primary code set
is strictly greater than 1/50 (standard separated cylinder pressure
argument); here the finite family makes the minimum margin positive.
This is a property of the primary paired family, not necessarily
the complete marked fiber at q.

For additional Farey cases use alternative dual stems from the
pinned research/2026-12-28-language/dual.txt, with each return
label the reversal of its original counterpart. We include only
dual rows for which the independent checker certifies the same
strong guarded stem and ordinary seam estimates. The checker uses
the original 11,508 unpatched rows in this step, checks their
distinct primary first digits and the same exact pressure-product
bound, then checks the new stems/return identities independently
rather than trusting the source's dual construction. For long
dual stems a 28-digit outward prefix with arbitrary remainder
in J is a conservative upper bound; the original strict guard
and seam margins still hold. No need to assume reversed labels
are prefix-free.

To obtain a separated variable primary subsystem in a dual row,
fix some s>1/50 for which the original two minimum-derivative
s-weights sum to more than one, by the strict product bound.
Every original code of k letters is uniquely read, and their
total ell^s weight grows exponentially in k by the derivative
product inequality. Reverse all such finite words, reversing
the order of the labels as well. They remain distinct and their
continuant weights are unchanged by reversal. Group by their
total digit length (only O(k) possible lengths). For some
fixed sufficiently large k, a group of one length has total
ell^s weight greater than 4^s, hence its minimum-derivative
weights at s sum to more than one. This gives a separated
full shift on the chosen equal-length words of reversed
labels, with dimension delta'_q>s>1/50. Assign to each word
its corresponding finite secondary return sequence. All
loops preserve the dual exact relation; no extra guard is
needed because arbitrary original dual return sequences are
already checked. If the common digit length is odd, group
two such words as one letter. This is a primitive one-vertex
graph with even total digit parity, positive separation,
and branching. In this dual case we use delta'_q for the
chosen subsystem, not a full dual-fiber dimension formula.

Extend both stems by the same return repeated enough times that
both have at least 31 digits. Choose an orientation A,B and a
complemented word Z so F_Z=1−F_B. The only allowed complement
replacements are 11→2,12→3,2→11,3→12 at the beginning; the checker
rejects any other case. This identity is verified as an integer
matrix identity, M_Z=(-1,1;0,1)M_B, including reversal of determinant.
It is important that the two bottom rows are equal.

Define H=M_Z^{-1}(n,-p;0,n)M_A. For corresponding oriented return
labels X_i on A and Y_i on B, H M_{X_i}=M_{Y_i} H. Appending any
common code leaves H unchanged because Z's initial complement is
unchanged. In particular abs(det H)=n^2 and the parity of the
chosen primary code determines the parity of both outward words.

For any safe finite join U, put

    P=A U Z*,  T=A U B*,  M_P=(a0,b0;c0,D),  V=H M_U,
    Delta=(b0−c0)/D,   h=4+Delta.

Multiplying gives exactly

    (n,-p;0,n)M_P = M_Z V M_Z^T,
    nD=(c_B,Q_B)V(c_B,Q_B)^T,
    nD(h−q)= k=det(M_Z)(V12−V21).

Every matrix and equality is tested by the separate forward-product
reader. Nonzero signed skew k is fixed when U and the parity are
fixed. Any cancellation in h's denominator divides k, since
if an integer divides D and b0−c0 it divides n(b0−c0)−pD=k.
Therefore D/|k|<=den(h)<=D. In particular |k|=1 gives exact
Farey adjacency |h−q|=1/(n den(h)). The discriminant of the
quadratic form defined by V is (V12−V21)^2−4 det(V);
it is nonzero for our fixed signed joins, including |k|=1.

## 2. Guard checks and actual spectra

The ternary digit images of J are separately verified disjoint and
invariant. The ordinary languages are reversal invariant. For a 3
with a legal radius-two window avoiding 131,2132,2312,2313,3132
or a legal radius-one window avoiding 131, an exact endpoint
calculation bounds the height by respectively 139957/34155 or
4369/1032, independently of the two exterior tails. Digit 1 or 2
has height <4. These ordinary bounds are below q−1/1000 at every
row using them.

The independent reader checks every noncentral 3 of u*3v directly:
take all possible first four new digits on each arm (generated
from the two return labels), evaluate each complete finite
outward prefix on J by direct reciprocal intervals, and add the
independent upper endpoints. This does not use the source
checker's shortcut that skips locally ordinary sites. It also
checks the finite suffix automata for each arm: every next full
return word is legal beyond the initial stem, with no forbidden
word ending in newly appended digits. Therefore any continuation
of the complete returns is legal there, and every new digit 3
has the ordinary radius-window bound. No claim of inclusion is
made just because a formal conjugacy holds.

At the ordinary seam Z* s A, the two extended prefixes and the
free digit s determine the first 15 outward sites. The reader
uses exact interval bounds with arbitrary tails at each visible
3 on both halves and at s=3 if that separator is selected.
At least two distinct separators, including 2, are available.
The margin is strictly greater than 1/10000. Beyond these
15 sites the comparison with the original marked half is made
with the same forward continuation, and only the inward exterior
has changed, including the first one or two complemented digits.
At least 13 matching inward digits remain; the uniform CF width
bound bounds the change by 2^(-12). The original checked
minimum margin 19/12900 is larger than 1/10000+2^(-12).
This argument is valid also at the outside ends with constant
2s, by choosing the ordinary separator 2 and its arbitrary exterior.

At the far seam of A U B* the source two signed joins use
X_i^4, a short exit, 24 twos, and a reflected exit and Y_j^4.
The independent reader enumerates both oriented tail contexts,
selects the finite exits, and checks that no forbidden completion
occurs beyond them. The middle buffer keeps every radius-window
3 separate from the other side. The two middle choices have
opposite k and |k|>2n by exact checks.

For our additional joins U the final four or more whole copies
of a designated return are fixed. Require no forbidden word in
the last max-ban-length-minus-one digits of A, followed by U
and the reflected corresponding suffix of B. This checks every
crossing word, all words internal to U, and every new radius
window containing a 3. The far seam is unchanged when replacing
B by Z, because their short terminal suffixes agree. Arbitrary
code before the designated final returns does not change the
tested suffix. If an odd paired return is available, adding it
before the terminal repetitions flips det M_Z without changing H
or the far seam; the same U then gives the other sign of k.
If no odd return is available, use distinct U's where found.
The dual-row search uses exactly the same finite-join condition
and proof. The search choices themselves are not used as a proof: each
published witness is independently checked against these exact
conditions and |k|=1. In particular the structured search is just
a way of proposing U=C_1 V_0 D_1*, with C_1,D_1 partial prefixes
of the same paired label and a short middle V_0. No implicit
conjugacy of partial prefixes is assumed.

The actual marked seam B*3A has a central height within
2*2^(-30) of q, because both extended stem prefixes admit
an exact q continuation; the earlier 3's at other sites follow
the same checked guarded stem windows. The inequalities above
leave all noncentral heights strictly below the center by
at least 1/20000 (and the same margin bound for arbitrary codes
and separators when the selected P is reused). At fixed U and
code parity, h is exact by the following fold, not a truncated
periodic numerical approximation.

For each selected free separator s, the identity

    F_{Ps}(x) − F_{P*s}(x−Delta) = Delta

holds identically where defined. To see this, after writing the
two denominators using the indicated shift, both are
D x+c0+Ds; the difference of numerator coefficients is exactly
Delta times these coefficients. Iterate this identity from
right to left along arbitrarily long codes of the two maps;
start with the bottom-continuant fractions and pass to the
uniform CF limit. Thus K, consisting of right fractions of
infinite P s_1 P s_2 ... with at least two allowed separators,
is the trace of a paired family with constant difference Delta.
Convert the other arm's first complemented word Z back to B
using the complement identity. The two arms chosen independently
then give the heights h+K−K at the marked 3. Each height is its
strict global maximum by the preceding guard.

The ordinary seams and constant-2 outside cuts allow truncation
at complete blocks with all rivals below the marked height
uniformly. Repeat these increasingly long padded words
separated by increasing 2 runs. For any fixed window size,
all sufficiently remote windows are from one such padded word
or consist solely of 2s; as the window size tends to infinity,
the CF truncation error tends uniformly to zero. This proves
membership in both L_3 and M_3 for each constructed height.
The independently reviewed [component refinement](../2026-12-28-component-refinement/proof.md#7-all-2-padded-finite-maxima-characterize-s)
identifies S on I=(4.082,4.52173) with the relative closure of
exact padded maxima. The mixed heights remain in I for
sufficiently long stems and are limits of those maxima, so are
also in S.

The two separator maps yield disjoint images of J. Their
absolute derivative is at least (5D)^(-2), since their
denominator is D(s+x)+c0 <= 5D for s<=3 and x in J. (The
source lower bound (4D)^(-2) assumed s<=2 and is not valid
for every row; this correction does not affect the qualitative
conclusion.) Bounded distortion and equal probabilities on
two maps give

    dim_H K >= log(2)/(2 log(5D)).

For diagonal choices the central value is exactly h and the
strict noncentral margin holds, giving a marked fiber of at
least this dimension. Finally if X_h had a finite labeled graph
presentation, two words with distinct right fractions in these
diagonal pairs would have a common state just after the center.
Splicing the left part of the smaller right value with the
larger right part produces a represented path with center > h,
a contradiction. This applies also to the classical sublevel.

## 3. Bounded multiplicity of every signed family

We give the elementary arithmetic argument, valid for either
sign of a nonzero discriminant. Fix a binary integral quadratic
form f(u,v)=a u^2+buv+c v^2 with Delta_f=b^2−4ac≠0. For
positive coprime u,v with max(u,v)<=C sqrt(M), the number of
pairs with f(u,v)=M is O_{f,C,epsilon}(M^epsilon) for each
epsilon>0. For each p^e exactly dividing M choose a chart in
which one coordinate is a unit. The projective residue is a
root of f(z,1) or f(1,z). For p not dividing 2 Delta_f or the
nonzero leading coefficients there are at most two roots per
chart. For each exceptional p the number is bounded
independently of e: in the quadratic case multiply by four
times the leading coefficient and complete the square, reducing
to square roots of the fixed nonzero discriminant; loss in
taking roots of the linear map is bounded by the p-valuation
of its nonzero coefficient. More explicitly if e exceeds
v_p(Delta_f), roots of Delta_f modulo p^e require that valuation
to be even, then the unit roots have at most two solutions for
odd p and four for p=2, with only a fixed p-power of lifts.
For smaller e use the trivial bound. In the degenerate-linear
chart a=0, b≠0 and there are at most p^{v_p(b)} roots. Thus
the number of combined records is O_f(4^{omega(M)})=O(M^epsilon),
by bounding each factor 4 with p^epsilon for large p.

Two distinct primitive positive pairs with the same combined
record have their cross determinant divisible by M. It is
nonzero by primitivity and positivity, hence at least M in
absolute value. Their angle is separated by a constant depending
only on C (product of lengths at most 2C² M). At most boundedly
many directions fit in the quadrant. This proves the bound.

Apply this to f(u,v)=(u,v)V(u,v)^T, M=nD, u=c_B,v=Q_B. The
pair is coprime by unimodularity and nD is fixed at any fixed
height in a signed family. The denominator Q_A is comparable
to Q_B: the exact relation M_Z H=(n,-p;0,n) M_A yields
a fixed nondegenerate projective relation, and the two
intertwined codes remain in compact allowed tail intervals.
For clarity the row identity alone gives both inequalities:
n(c_A,Q_A)=(c_B,Q_B)H, and the converse using H^{-1}.
The positive entries of the actual bottom rows give
their norms comparable to their respective denominators.
Consequently D is comparable to Q_B² by the CF product bound.
The quadratic form has nonzero discriminant as shown in Section 1.
A primitive bottom row determines the reversed CF rational
and at most two finite digit words by the Euclidean algorithm.
The fixed residual determines M_A from M_B (with its determined
complement) and the exact M_A identifies its digit word on J.
The primary label sequence is then uniquely parsed by the
separated first digits; for reversed original dual letters it is
parsed from the end using their suffix-free property. The selected
equal-length groups are also prefix-free. Thus the number of common codes yielding
a given height is O_epsilon(D^epsilon).

If the primary orientation is G=A rather than B, the bottom
row relation expresses nD with the congruent quadratic form
V0=n² H^{-1} V H^{-T}; it has nonzero discriminant, but we
can still count multiplicity on the B row. This avoids any
assumption that the secondary labels themselves are prefix-free.

## 4. One-coordinate narrow-window renewal

We explain the input needed for the counting argument. The
finite primary code letters have distinct first digits. Restrict
the variable code to even total primary digit parity. If both
letters have even length, use the original one-vertex graph.
If both have odd length, group letters in pairs, with four
prefix-free labels. If one is odd, use the two parity states
with the even label a loop at each state and the odd label a
transition between them. This is a finite primitive graph in
all three original-row cases. In a dual row instead use
the separated equal-length subsystem constructed in Section 1,
with its dimension denoted delta_q for the rest of this argument.
For the original case its compact sets have dimension delta_q:
grouping letters does not change the infinite set, and in
the two-state graph every infinite label code is still allowed
from either start state. The same pressure-zero argument
as before applies.

For completeness the requisite counting estimate is the standard
one-coordinate consequence of Naud's high-frequency contraction
theorem (Expanding maps on Cantor sets and analytic continuation
of zeta functions, Ann. Sci. ENS 38 (2005), Def.2.1 and Thm.2.3,
[paper](https://www.numdam.org/article/ASENS_2005_4_38_1_116_0.pdf)).
The same argument has already been worked out for an exact CF
graph in the repository's [short-window theorem](../short-window-410.md#2-high-frequency-transfer-and-a-uniform-short-logarithmic-counting-window).
Here are the verification details for this small finite graph.

Place disjoint copies of J at the vertices, subdividing into
the cylinder intervals for the outgoing prefix-free labels.
On each such interval the inverse of the CF label map sends
it onto the next vertex's copy of J, containing precisely that
vertex's outgoing cylinders. This is a C^2 expanding Markov
map with primitive edge graph. Its roof tau=log|T'| is positive.
At a branching vertex choose two loops beginning with distinct
first labels: for the mixed parity graph take the even letter
and two copies of the odd letter; the one-vertex cases are
immediate. The words AB and BA are distinct with equal digit
length (different first labels, prefix-free), so the infinite
reversed repetitions give distinct fractional values p1,p2.
Both past branches may precede any outgoing interval at that
vertex. The derivative, in the present fractional argument x,
of the difference of their limiting temporal distances is

    2(p1−p2)/[(1+p1 x)(1+p2 x)] ≠ 0.

This follows directly by summing the telescoping logarithm of
CF derivatives, not by a numerical frequency test. It checks
Naud's NLI condition at survivor points. The Ruelle operator
on C^1 branches therefore has polynomially bounded high-frequency
resolvent on a strip to the left of delta_q, with exponential
decay of powers. The right strip and bounded frequencies are
handled exactly as in the cited verified proof: derivative
Lasota–Yorke bound from uniform CF distortion gives essential
spectral radius <1 near the line, the primitive positive
eigenprojection is simple at delta_q, and a hypothetical
unit-eigenvalue on the line at nonzero frequency gives by phase
alignment and taking powers an obstruction at arbitrarily high
frequencies, contradicting contraction. Compactness and analytic
perturbation give the strip at bounded frequencies; on the
right use the trivial exponential loss in real-part displacement
and near the boundary the resolvent identity. Thus the path
transform has one simple pole and polynomial growth. The
residue is positive and bounded above and below uniformly for
terminal survivor points and fixed start/end states, by the
positive eigenfunction/eigenmeasure.

If L is any fixed primary stem and x a terminal survivor of
the initial parity state, count variable words W which are
loops there and satisfy

    T <= −log |F_{LW}'(x)| <= T+h.

The transform is the resolvent applied to
1_initial |F_L'|^s. Laplace-inverting a smooth test of the
normalized time window and shifting the contour past the
simple pole gives main term comparable to h exp(delta_q T)
and an error O(h^(-B) exp((delta_q−eta)T)) for fixed B,eta>0:
the smooth transform gives arbitrarily high polynomial
decay beyond frequency 1/h by integration by parts.
Choose kappa>0 with kappa(B+1)<eta. Positive smooth
majorant/minorant of the interval show uniformly for
exp(-kappa T)<=h<=1 that the count is comparable to
h exp(delta_q T). This is the exact one-coordinate estimate
used below. Constants may depend on the finitely many label
systems and fixed stems, so common positive constants exist.

## 5. Freeze a terminal suffix; count distinct heights

Fix a signed family, including its tested far join U and
initial orientation. If needed include one fixed odd return,
so the desired skew sign is obtained with all subsequent
variable codes having even total digit parity. Write the
primary word G=L W E, where L is now a fixed stem, W is a
variable loop in the just-described parity graph and E is a
large even number of repetitions of the designated last
primary return letter (or the long even subgroup loop plus
the fixed designated suffix in the dual case as specified below). This preserves H, the sign, and the
checked terminal contexts. In the two-signed source families
any sufficiently long even terminal repetition works; in the
new short/folded joins the designated terminal word is part
of the independent witness. Use the corresponding secondary
returns on the other arm. The finitely many initial choices
affect only constants.

Choose a small positive beta, put lambda=2 beta, and choose
the first sufficiently long even terminal repetition with
ell_E<=R^lambda. The fixed-letter scale product bounds give
ell_E comparable to R^lambda uniformly. Then

    |r_G - x_{E*}| <= ell_E,
    ell_G = ell_E |F_{LW}'(x_E)|,

where r_G is the reversed past coefficient and x_E=F_E(0).
With G being either primary orientation, nD=Q_G² f_0(r_G)
for a fixed quadratic polynomial f_0, obtained from V or its
congruence in Section 3. Its values are uniformly bounded
above and strictly away from zero on all actual r_G,
by D comparable to Q_G² as proved there. Since
x_{E*} is within ell_E of such values, f_0(x_{E*}) stays
strictly positive for small R. The fixed polynomial is
Lipschitz on [0,1].

Choose a fixed surviving tail z in the terminal parity state.
In the original-row case E is an allowed even return loop,
so x*=F_E(z) is a survivor in the initial state and differs
from x_E by at most ell_E. In the dual subsystem select a fixed
even loop word G_0 from the equal-length group and use
E=G_0^k C_0, where C_0 consists of the fixed four (or more,
even number of) copies of the designated terminal return.
The latter restores exactly the tested suffix, regardless
of what G_0 ends in. Choose k to give ell_E comparable to
R^lambda. Then use x*=F_{G_0^k}(z), a survivor; it differs
from x_E by at most ell_{G_0^k}=O(ell_E), by the fixed
suffix distortion. The parity and signed skew are unchanged.
This preserves every stated approximation and the scalar
renewal still has a survivor terminal argument.
The log derivative of any CF prefix is uniformly Lipschitz
in its terminal argument. Combining the exact skew identity,

    |h−q| = (|k| ell_E/f_0(x_{E*})) |F_{LW}'(x*)|
              (1+O(ell_E)).

No factorization of the quadratic form or two-coordinate
renewal is needed for this step, including if its
discriminant is negative. The error is uniform in W.

Put T=log(|k| ell_E/(R f_0(x_{E*}))) so
T=(1−lambda)log(1/R)+O(1). Take a time window symmetric
about T of length comparable to a sufficiently small constant
times R^beta. By the scalar estimate, provided beta is
small enough relative to (1−lambda)kappa, at least

    c R^{beta-(1−lambda)delta_q}

variable return loops are counted. The relative error O(ell_E)
is o(R^beta), so all their actual signed heights lie within
R^(1+beta) of t=q±R. Moreover D comparable to 1/R follows
from the nonzero fixed k and skew identity. The quadratic
multiplicity bound shows that for any epsilon>0 the number of
distinct heights in that window is at least

    c_epsilon R^{beta+epsilon-(1−lambda)delta_q}.

Since the finite list satisfies min delta_q>1/50, choose
beta and epsilon strictly positive sufficiently small that
(1−2 beta)delta_q−beta−epsilon>1/50 for every row and
the uniform renewal width condition holds. This proves the
stated uniform R^(-1/50) lower bound. Denominators are
comparable to R^(-1) and the strict fiber dimension lower
bound is log(2)/(2 log(5D)) >> 1/log(1/R).
When |k|=1 the very same argument proves the exact Farey
condition at every signed base in the witness list.

This weaker-exponent argument intentionally avoids the
source's more refined R^{−delta_q+beta+o(1)} count at a
fixed beta and does not claim the full-fiber version at 4.1
and 4.3 from the source. It is enough for all 11,508
rational bases and for the new verified Farey subfamilies.
It is a narrow-window count of individual rational points,
not a proof that the real target t belongs to either spectrum.
