The complete literal certificates, independent checkers, discovery sources/logs and member checksums are in [grid-residual.tar.zst](grid-residual.tar.zst). Extract with `tar --zstd -xf grid-residual.tar.zst`, enter the resulting `grid-residual/` directory, and use the replay commands below. The JSON geometry summary and independent receipts are also visible directly here.

# Eleven strict rational fibers in one short language, with exact residual transfer

1 January 2027 JST. Base main `ff7b8006ffdbaf8ca6d928415cab8932dc0ab9b8`.
All results below concern a **finite family of exact marked witnesses
and their explicitly constructed Cantor subsets**. They do not prove
an interval inside the spectra and do not update the interval ledger.

## Uniform finite family and physical scales

For each of the eleven grid levels

    t_k = 4.1 + k/5000,   0 ≤ k ≤ 10,

there is a compact Cantor set K_k of fractional arm values with

    dim_H K_k > 1/25,    t_k + (K_k−K_k) ⊂ S ⊂ L₃∩M₃.

All use the same five reversal-invariant ordinary bans
131, 2132, 2312, 2313, 3132 and common exact noncentral height
bound (G=139957/34155<4.097702). Literal certificates are in
`certs/k*.json.gz`, with per-certificate direct recurrence
and independent matrix/DFA audits in `audits/`.
The table uses the conservative **literal weight proof** at each
level (even when the transfer lemma below improves one dimension
bound), and the exact lower bound g_k on diam K_k (displayed in
decimal for readability). Orient the two arms so that the smaller
fractional tail lies on the left; their exact matched physical
values satisfy x+y=t_k−3, so this swap preserves dimension and
diameter. Stems refer to this orientation.

| k | t | stem lengths | literal dim lower | loops | g_k lower |
|---:|---:|---:|---:|---:|---:|
|0|4.1000|5,5|1/5|66|3.12284e−4|
|1|4.1002|5,6|1/10|322|1.87595e−5|
|2|4.1004|22,22|1/25|5|6.05794e−17|
|3|4.1006|13,12|1/16|46|1.39460e−8|
|4|4.1008|4,5|1/25|4|1.14270e−14|
|5|4.1010|5,5|1/25|5|1.47794e−8|
|6|4.1012|4,5|1/25|3|6.51970e−4|
|7|4.1014|58,51|1/16|10723|8.47301e−36|
|8|4.1016|9,8|1/25|517|5.17561e−7|
|9|4.1018|114,107|1/17|10723|6.14974e−72|
|10|4.1020|4,5|1/25|6|1.01302e−12|

Exact values are in `grid-geometry.json`. The diameter of
K_k−K_k is at least 2g_k; only 2 of the 11 certified radii g_k
exceed the grid spacing 0.0002 (k=0,6), and also only those
two lower diameter bounds exceed the spacing. A large diameter
does not imply that the difference set is an interval. Conversely
a small *certified lower bound* does not show the actual set is
small. Several short stems share the same entrance configuration:
k=6 and k=10 have exactly the same oriented stems
2122 and12121, but their distinct height equations and paired
return families still have to be checked separately.
The k=0 literal bound 1/5 does not improve the older complete
marked-fiber sharp lower dimension 0.244; it gives a small-language
explicit subset with concrete physical scale.

For context, the separate 4.1001 7413-loop certificate has
diam(K−K) lower about 8.0074e−105 from long stems; the short
4.1002 certificate gives a much larger explicit physical scale
without implying any neighborhood is filled.

### Uniform literal proof mechanism

For t=p/n, positive integer n, let

    H_t = [[0,n],[n,3n-p]],
    C_w = product over digits d in w of [[0,1],[1,d]].

For each literal pair of stems u,v, compute H=C_u^T H_t C_v.
Each paired return (a_i,b_i) satisfies C_{a_i}^T H C_{b_i}=±H.
The stems begin with two binary digits. The ordinary suffix-state
machine remembers the longest suffix which is a proper prefix
of a forbidden word. Every loop returns to its own initial suffix
state and all cut interfaces can be padded immediately by 2s.
All pairs of seams are thus valid; the direct literal checker
instead verifies the finitely many distinct first/last-three
interfaces, sufficient since no ban has length above four.

The finite matrix identities prove exact paired infinite sums
because each return extends both arms with positive-length
words, and the normalized residual is always bounded while the
physical positive prefix denominators grow without bound.
Thus matched choices have central height t, and any independent
arms can be cross-mixed. The strict ordinary bound follows by
checking every legal radius-two window at a noncentral 3, with
exterior interval J=[5/19,19/24]. Both audits verify the entire
independent entrance rectangle stays above G and below 4.52173.
All other sites have digit≤2 and height<4. Hence mixed words are
actual strict Markov maxima. Truncating at complete returns
and padding with all 2s gives strict finite-defect maxima with
the same guard; their limits lie in S by the existing ordinary
support theorem (and in L by increasingly accurate concatenation
with long all-2 separators). This is precisely the common proof
of the earlier 4.1001 and short-entrance 4.1002 certificates.

For each literal IFS, the left-loop images in J are pairwise
separated: the direct checker orders complete rational endpoints,
whereas the independent matrix checker proves the left words
prefix-free and uses first-digit cylinder separation. Lower
derivative bounds (m_i=576/(19c_i+24d_i)^2) for each loop
and literal rational weights (z_i>0) satisfy
(z_i<m_i^s), sum z_i>1, at the stated exponent s.
Give the branches probabilities z_i/sum z_i; by continuity
choose a slightly larger exponent preserving the inequalities.
Stopping at the first code-word whose product of derivative
lower bounds is below a scale r gives uniform separation
at least a fixed gap times r between different stopping
cylinders, and mass O(r^s). Thus the strict dimension
inequality holds by the mass-distribution argument given in
the companion package. The common stem is bi-Lipschitz on J.
The physical lower diameter g_k comes from two separated extreme
loop cylinders after the stem, each containing actual K_k points
(by repeating its loop forever). No interval claim follows.

## Exact residual/suffix transfer across distinct rational levels

**Criterion.** Suppose two rational heights t,t' have stems
u,v and u',v' accepted by the same ordinary suffix language.
If their primitive transformed residual matrices agree up to
sign and their suffix-state pairs agree, then the same normalized
two-tail equation and language is available after the stems.
Every paired return family preserving the first residual and
returning to its two states can be reused at the second without
new return discovery. If the matrices agree up to sign and
transpose and the states are swapped, the same holds after
swapping each pair of loop words. The ordinary/noncentral
guard and independent entrance rectangle must still be checked
**separately for each new pair of stems** before claiming S
or either classical spectrum.

This is not merely a transfer of one periodic solution.
The complete normalized allowed fiber satisfying H(X,Y)=0 is
the same (or swapped), so a common matched-return Cantor
family transfers exactly. For transpose, its normalized left
and right projections are bi-Lipschitz related by

    Y = -(bX+d)/(aX+c), for H=[[a,b],[c,d]].

On the compact set of feasible solutions in J² the denominator
aX+c cannot vanish (otherwise the numerator must also vanish,
contradicting det H≠0). Thus both the denominator's absolute
value and its reciprocal are bounded. The two-point Möbius
difference identity then bounds |Y−Y'| above and below by
positive constants times |X−X'|. This remains valid even if the
feasible set is disconnected. The physical stems are also
bi-Lipschitz maps on J. In particular a common normalized
return family has **equal Hausdorff dimension** in the two
physical left-arm realizations, including under transpose.
Physical diameters need not be comparable by a fixed universal
constant; the stems may differ greatly in length.

An elementary necessary arithmetic constraint is that identical
primitive residuals (even up to transpose and sign) require
the same reduced denominator n. The original H_t is primitive
since gcd(n,p)=1; it has |det|=n² and Smith data (1,n²).
Both multiplying by integral unimodular matrices and transposing
preserve coefficient content and this data. Thus all literal
states retain primitive determinant n². These Smith data alone
are **not sufficient** for transfer: actual residual equality,
ordinary suffix-state agreement, positive-digit stems, and
stem-specific guard are additional obligations.

### Concrete transfer: levels 4.1014 and 4.1018

The initial independently found literal three-loop controls
in `controls/` have t=20507/5000 and t'=20509/5000.
Their residuals are

    H7=[[3293,5617],[969,-5939]]
    H9=-H7^T,

and the suffix pairs are both (2,2). All three paired returns
are literally identical after swapping their two words.
Enrichment of the first normalized SCC gives a branch
reached by additional outward words 11133 and1331.
Append them to the first stems, and append their swapped pair
to the second stems. The new residuals and states are

    H7=[[-1030,-3940],[6261,-322]], states (3,31)
    H9=-H7^T,                         states (31,3).

A single enriched discovery then provides **10,723** literal
paired returns for both heights, swapped word-for-word.
`verify_transfer.py` checks all equalities, all suffix returns,
the extension relationship and primitive Smith data (1,25000000).
Both full literal certificates separately pass the ordinary
guard, seam, padding, separation and exact weight audits.
The first has literal >1/16, the second literal >1/17;
the dimension-preserving common-fiber transfer also gives >1/16
for the latter subset. This is an exact reuse of an entire
finite IFS rather than numerical resemblance of heights;
no classification of all transferable classes is asserted.

## Mixed-level cross-rectangle criterion and finite grid geometry

After orienting each exact-level family as in the table, write
its lower physical arm set K_i and its matched upper arm set
R_i=t_i−3−K_i. Both have the same ordinary five-ban safety
language and first two binary digits. For any two levels i,j
whose exact independent stem rectangle lies strictly between
G and 4.52173, it follows from the uniform literal proof that

    3+K_i+R_j = t_j + K_i−K_j ⊂ S ⊂ L₃∩M₃.

The equality is an identity of sets, not an interval assertion.
The proof allows different stems and entirely independent
loop choices, since noncentral bounds and strict padding
were checked for each arm separately; the only additional
condition is the mixed central rectangle guard. The full
ordered-pair certificate gives **89 safe out of 121**.
For the remaining 32 no membership statement about the entire
mixed product follows from this test. Some individual heights
may still be safe.

The stem-rectangle outer hull union already covers the target
window [4.1,4.102], but this coarse necessary cover does not
imply any real height is attained. Refining each K_i to the
outer hull of its **first complete loop cylinders**, rounding
outward at scale 10^9, and taking cross-sums gives 303
uncovered positions within the same window. The largest
uncovered open interval is exactly

    (4.100400001, 4.100548029), width 0.000148028.

It is absent from the **restricted eleven fixed-level-fiber
cross-product model**. This holds even when including all
121 modeled products, not just the 89 uniformly safe ones.
It is emphatically not a classical Markov or Lagrange
spectrum gap: other representations outside these finite
families can enter it.

For a constructive complementary diagnostic, take up to 32
repeated-loop periodic codes per level, sampled across sorted
physical left cylinders, and match the right arm exactly.
For each of the 89 safe ordered combinations take all such
cross-pairs, enclosure their exact real heights by decimal
rounding outward at 10^24, and retain only those enclosures
wholly inside the target window. Add the 11 exact rational
grid points. This gives 5,183 witness enclosures; a greedy
disjoint interval selection certifies at least **4,808
distinct actual heights**. The ordered enclosure chain,
including both grid endpoints, has maximal possible step

    37007427839738502511 / 250000000000000000000000
    ≈ 0.00014802971135895402.

Indeed each interval includes an actual point of S, and
successive actual points differ by at most the maximum of
the two cross-endpoint distances. The order of the exact
points inside their enclosures is irrelevant: the resulting
chain from the left endpoint to the right endpoint cannot
cross any actual gap longer than that maximum. This is a
rigorous **upper bound** on any actual S/L/M gap wholly inside
[4.1,4.102], not proof of a gap or interior. It improves the
trivial step bound 0.0002 of the selected grid; no claim of
a globally best previously known bound is made.
The largest restricted-model gap and this witness-step
upper bound nearly coincide, so merely refining the current
finite families' outer hull without admitting new
representations cannot close that restricted hole.
The user-facing interval ledger must remain unchanged.

All of these computations (guard matrix, exact physical
diameter lower bounds, conservative outer union, witness
enclosures and chain bound) are recorded in `grid-geometry.json`.
The separate exact `audit_grid_geometry.py` uses reverse
matrix products, a different union sweep and repeated matrix
multiplication, independently reproducing the results and
checking all 11 residual return identities.

## Exact replay and discovery scope

From this directory:

    for k in $(seq 0 10); do
      python3 -BS audit_level.py certs/k$k.json.gz | diff -u audits/k$k-digit.json -
      python3 -BS audit_level_matrix.py certs/k$k.json.gz | diff -u audits/k$k-matrix.json -
    done
    python3 -BS verify_transfer.py | diff -u audit-transfer.json -
    python3 -BS grid_geometry.py manifest.json | diff -u grid-geometry.json -
    python3 -BS audit_grid_geometry.py manifest.json grid-geometry.json | diff -u audit-grid-geometry.json -
    sha256sum -c SHA256SUMS

The two three-loop controls can also be replayed separately.
Proof checks require only the literal compressed certificates.
Discovery sources and logs are in `discovery/`; searches
use the finite rational residual automaton, exact integer
state hulls, and partial BFS/DFS/return graph enrichment
as in the companion packages. Short stems are preserved
for each possible SCC entry, not just one root. When a
discovered SCC is huge, the local search restricts to states
with dist(root,v)+dist(v,root)≤D: the union of shortest
out-and-back paths stays inside this subset, so the induced
subgraph remains strongly connected, while being far smaller.
At the two harder levels, random cycle discovery and local
exact-state DAG stem compression found the shared residual.
The initial 4.1001 graph's additional targeted expansion
plateaued below the desired 1/10 pressure diagnostic even
with over 21,000 states; no improved proof at that level
is claimed. The present 11-point result consists solely of
independent literal proofs and finite-family geometry.
