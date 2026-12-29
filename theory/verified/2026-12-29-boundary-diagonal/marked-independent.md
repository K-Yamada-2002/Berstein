# Full marked arms and sharp local mobility

This supplement identifies how the finite marked-arm check combines
with the general boundary and diagonal theorems. It does not adopt
the determinant-100 global gap results or the mixed set's two claimed
endpoint classifications; the strict competitor bounds below only
need the exact defining periodic pairs and the greedy path checks.
The shared state-enumeration code is checked by independent_marked.py.

## Completeness and strict mixed competitor bounds

Fix q=41/10 or 43/10. Any bilateral word attaining its maximum q
at a marked digit necessarily has ternary digits and center 3:
digits ≥5 impossible, and after excluding those, a 4 gives height
at least 4+2/5>q. Centers 1 or 2 have height ≤2+2*.8<q.
The two arm fractions therefore satisfy Y=q-3-X. Their tails
belong to J=[2637/10000,3957/5000], an invariant ternary interval
with contraction. Every excluded word among the 39 or 137 lists
has an internal 3 whose height lower bound using its finite visible
neighbors and J exceeds q. These tests are independent exact
rational evaluations in the checker. The lists are reversal
invariant. Thus both outward streams obey the corresponding
finite suffix automaton.

Maintain their fractional future relation by an integer matrix
M with determinant absolute value 100, initial
[−10,10(q−3);0,10]. Reading a digit on the X stream multiplies
M on the right by its digit matrix; reading on the Y stream
multiplies M on the left by the inverse digit matrix, with sign
normalization only. The retained suffix states give rigorous
future hulls by taking the first 48 digits of their alternating
greedy extrema and applying the exact prefix to J. A pair of
hulls can support the relation iff the bilinear equation for it
has a zero in the rectangle; this is iff the four corner values
have min≤0≤max, by continuity and extrema of a bilinear
function. The chosen schedule for the next stream has no effect
on completeness, provided all allowed digits on that stream
with possible future relation are tested. The checker verifies
the candidate list, the schedule and all such transitions from
every reachable vertex using independent corner tests and
matrix operations. It recomputes the live and recurrent trims.

Every genuine equality pair gives an infinite path of this graph.
Every infinite path ultimately enters its one recurrent component:
outside the component there are no directed cycles, since a cycle
with live future would also have infinite past. Both streams advance
indefinitely in that component, since neither single-stream
subgraph has an infinite path. Conversely along any such path
take at a remote vertex a pair of fractional values satisfying
the displayed rectangle relation, and pull them back to the root.
Each arm's prefix cylinder converges to its actual continued
fraction. The initial affine equality is closed and therefore
holds at the limit. This proves the future equality for all
retained paths, but alone does not show height safety.

Stop each path once in the recurrent component and with at
least 14 digits on each arm (q=4.1) or 10 digits (q=4.3).
There are 202 or 38 retained entrances, after rejecting exactly
4 or 14 with some visible noncentral 3 already too high for
all exterior tails. All true marked witnesses survive. Rebuild
the unified outward graph of the two separate projections of
these entrances, with a common root, explicit prefix chains,
and silent edges for reads on the other stream. The inward
graph reverses those edges; from the root read the central 3
and then continue in a fresh outward copy of any entrance.
This larger inward graph allows arbitrary independently chosen
opposite arm, plus infinite backward continuations never reaching
the root.

At each visible noncentral 3, maximize both fractional remainders
using greedy alternating digits, keeping all possible next states
under silent closure. Each such maximum is a real eventual-periodic
fraction: the subset/parity recurrence eventually repeats, and
all its finite prefixes are realizable, hence the whole stream
is realizable by compactness. Silence-only subgraphs contain no
infinite path, so accepted digit streams do correspond to
infinite paths. These two maxima bound the actual independent
mixture competitor (they need not be simultaneously attained).
For q=4.1 all but four visible 3-edges are bounded below
A_q by the rational value 4.0990652; for q=4.3 the corresponding
bound is 4.2999. The four exceptional edges have exact greedy
word pairs defining A_q, with

    A_4.1 = 4.099065623213021123332497... ,
    A_4.3 = 4.299938890584378879048184... .

The checker identifies the pairs by comparing infinite
eventual-periodic strings, not floating-point heights. Moreover,
in the greedy inward stream at each exceptional edge, the
common root is absent from EVERY subset state, including the
whole repeated cycle. This last fact is essential.

In an actual mixture, the inward path of a 3 at site i≠0
passes through the root after the finite visible word between
site i and the center (exclusive). The root entrance edge is
visible, so reaching the root cannot be hidden in a silent
transition at that point. Hence the actual inward arm cannot
equal the greedy maximizer: it must already differ within
those |i|-1 digits. The other remainder cannot exceed its
own greedy bound. Therefore every noncentral 3 is strictly
below A_q, including all exceptional types. Non-3 centers are
trivially below it. We conclude that all independent mixtures
of projected arms have this common strict competitor ceiling,
while on the original paired paths the central height is exactly
q>A_q. Thus every projected arm really occurs in a marked
maximum word, and the projection system is exactly the complete
set D_q of single arms, not merely an upper language.

The preceding argument gives the sharper quantitative margin.
Let U denote the digits between mark and competitor in outward
order, L=Q(U)^-2, using 1 for the empty word. In an exceptional
competitor the earliest differing inward digit from the greedy
word incurs a loss at least a fixed multiple of the common
prefix cylinder scale, by the positive digit gap and uniform
CF distortion. That scale is ≥cL by continuant reversal and
monotonicity of denominators. Hence

    A_q - h_i ≥ c L , uniformly in each actual mixture.

At nonexceptional competitors this is automatic from the
fixed strict bound relative to A_q; sites with digit 1 or 2
also have a fixed margin. An exceptional edge cannot occur
immediately next to the center, since its inward state would
be the root at step zero.

## Primitive presentations and safe Lagrange exits

Determinize the outgoing silent graph by epsilon closure,
collecting the possible terminal vertices after the next
visible digit. Accept all nonempty state subsets; equal
languages are the stabilized partition of states by their
future words. The independent checker uses the separate
Hopcroft algorithm on this finite deterministic automaton
completed with a reject sink. The resulting graph has 145
states for q=4.1 and 436 for q=4.3. Remove transient sources:
all paths enter a closed primitive core after at most one
or two visible digits, with sizes 144 and 434, respectively.

The corresponding realized CF set is a finite disjoint
union of entrance cylinders over these primitive cores.
Their full dimension d_q satisfies .24<d_4.1<.25 and
.31<d_4.3<.32 by the direct positive/negative polynomial
pressure tests on the reconstructed cores. These broad
rational brackets suffice for mobility and measure zero;
no identification with an earlier high-precision pressure
automaton is needed. The existence of an Ahlfors
d_q-regular law follows directly from the path pressure
argument in criterion-independent.md on each core and finite
disjoint unions. Equality-pair fibers are affine graphs
y=q-3-x over this single-arm set, so they are uniformly
Ahlfors d_q-regular as well. This replaces the need to
assume uniform all-entrance regularity from dimension alone.

For every t near q in the mixed sum T=3+D_q+D_q,
the two arbitrary arms chosen in D_q have all noncentral
heights <A_q. Thus for t>A_q the mixture is a Markov
realization. It is also a Lagrange realization: preserve
successively longer initial prefixes of the chosen arms,
using any paired-path witness for each prefix. From each
terminal recurrent vertex extend via a connector to the
nonempty subgraph with all digit-3 edges deleted and
sinks removed (387 or 1459 vertices verified). Along an
infinite path in that subgraph both streams advance, by
the bounded single-stream run test. Cut the chosen arm deep
inside this binary continuation, and concatenate these marked
blocks separated by increasingly long runs of digit 2.
Every fixed-radius limiting noncentral window is from an
allowed independent mixture, an all-binary word, or a seam
inside binary digits. In the first case its limiting
height is ≤A_q (uniform noncentral bound); in the others
≤3.6. More formally if the radius grows after a diagonal
subsequence, each high competitor window lies either within
a block sufficiently far from both endpoints, or in a binary
zone of diverging radius at the endpoints. CF continuity
bounds its height limit accordingly. Central heights converge
to t, giving limsup exactly t. This argument suffices near q
and does not need the separate exact mixed-gap endpoint
claims in the owner file.

By reflection q-3-D_q=D_q. Hence T=q+D_q-D_q.
Using the independently reviewed near-diagonal theorem, each
of these restricted mixed-family sets in a sufficiently small
neighborhood of q has quasi-Assouad dimension 1; its ordinary
dimension is 2d_q <1 and it has measure zero using Moreira's
dimension theorem, or already by the elementary upper bound
for the measure-zero conclusion. Every sufficiently small
r-scale neighborhood of a window at size R can be almost
filled in the power-scale sense without an actual interval.
These are properties of this particular subset of L∩M,
not exclusion gaps of the full spectra.

## Sharp local mobility

Let a be any marked maximum-q word, and Q_N the larger of
the first-N continuants of its two outward arms. Fix the first
four digits on each side. Since the full equality fiber is
Ahlfors d_q-regular, every small ball about its pair has lower
covering bound c(R/r)^d_q; the first-four restrictions hold
throughout that ball at a sufficiently small uniform radius
by cylinder separation. Every equality word avoids the
three bans (see independent geometry argument). Strip the
fixed four digits to put its pair in the corresponding
three-ban product. Here the central function is smooth
with both partials nonzero. A fixed sufficiently small
ratio r/R makes the regular lower count exceed the
boundary theorem's C(R/r)^.2199999. Thus every small
central perturbation in a band of size cR is realized
within distance CR of the original pair, even with
Lipschitz perturbation of the central observable of
norm ≤cR and seminorm ≤c, after reducing constants.
The entire changed word still avoids the three bans:
within each arm by construction, and across the center
by the fixed four digits and reversal symmetry. Therefore
the exact global ceiling is B=6sqrt(1495)/53.

Choose R=c Q_N^-4 for small uniform c (the finite small-N
cases absorbed by the constants). The O(R) changes of arm
fractions preserve the first N digits because a digit
difference before N entails a loss ≥c' Q_N^-2; this is
the same gap-and-distortion argument. A competitor at
site 0<|i|≤N has the inward fraction changed by O(R)
through its fixed intervening digits; the outward fraction
changes by O(R/L), because inverting its fixed prefix
through site i has derivative O(Q(U)^2), with at most a
factor from the digit at i. The original margin is ≥c'L
as proved above, and L≥Q_N^-2, so R/L≤c L. Thus choosing
c sufficiently small keeps every such competitor strictly
below A_q. If the competitor allowance is instead
(A_q+q)/2 there is fixed slack, and the identical
argument works with R=c Q_N^-2. This proves the sharp
mobility powers without relying on an unverified
determinant-100 gap result.

The remote ceiling B is strictly larger than q and the
changed arms may leave D_q. Neither this band nor the
boundary-fiber dimension bound proves an open interval
in the actual spectra at q.
