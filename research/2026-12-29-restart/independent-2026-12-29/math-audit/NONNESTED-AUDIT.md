# Independent audit of the restart argument at cc464af683090c17b986caa100a1ce412f16be89

Scope: the mathematical implication of the finite verifier's success,
including the restart geometry, rank obligations, reuse of earlier
responses, and the limiting argument. This is not a full numerical replay.
The old Hazel closed-cover/rank proof, original 11-rule mark completeness
and history audit, exact complement of the old partial replay, complete
supplement, the new height guard and its padding property remain
explicit antecedents. A saved pending list alone is not a fresh independent
verification of the old complement. No new interval is asserted by this
audit before those antecedents have been checked.

## The nonnested proof

Fix a small coefficient-ratio perturbation and a generic target in the
interior of the verified root band. A current configuration consists of
two actual ordinary finite paths from the fixed stems, optional menus,
and a certified table cell containing the target. Track the actual
ordinary states independently of the menus.

Within a segment with no rewinds, keep the following invariant:
every pending specialized prohibition which began before the current
boundary is either (a) weakly protected by the old rank, (b) explicitly
protected by a strong simultaneous local instruction while a protection
procedure is in progress, or (c) impossible to complete in any ordinary
Hazel infinite continuation realizing this target and the selected menus
and prefixes in the current segment. Ordinary closure is required here,
not the conclusion that a newly restricted continuation exists.

An omitted first-landing mark, or one waived by the new `focus`
height check, belongs to case (c): if the specialized word completed,
the later ordinary continuation would satisfy all of the original
outward cylinder/height necessary tests, contradicting omission.
The completion impossibility is inherited by nested extensions of that
segment. A hypothetical old hand from a free parent leading to a
table cell must also be legal in the specialized automaton. Indeed,
if that hand completes a new forbidden word, the word started before
the hand (each arm has at most eight new digits; the shortest relevant
rule including its activation has length at least nine). A weak
condition prevents completion of its monitored core, and an earlier
height waiver is contradicted by an ordinary target continuation from
the hypothetical landing. Strong duties are absent at a free parent.
This explains why `cover` may omit vertices on which the proposed
old hand is not G-legal, without presupposing the desired restricted
infinite continuation.

For a rewind, `group` enumerates all compatible actual ancestor
histories; it includes the fixed-root case and every possible incoming
edge, using only outer shape bounds/intersections. No actual ancestor
can be lost by these necessary conditions. The replacement word V
follows G from the remembered ancestor vertex, so any forbidden
completion across the old/new boundary or within V is prohibited.
The old segment's height waivers are not transferred. At the new
boundary all G-live residual words are reconsidered by `allowance`:
if their next digit is not allowed by the menu, the residual is
discharged while the menu is in force; otherwise the residual begins
with a nonempty monitored run equal to a suffix of an old core,
of length at least the new rank. The old weak-condition argument
therefore applies even if the residual also has a nonmonitored post.
The restart landing forbids every compulsory alarm and every cut
cell, including partial/history cuts, so no strong obligation is
silently installed. Any future rewind restores the actual automaton
history and checks all live residuals afresh, including ones previously
discharged by a menu.

The geometric formula in §4 is the actual Möbius-coordinate change,
not a comparison of unrelated normalized targets. If F has determinant
of absolute value one then
[
 |F(b)-F(a)|=(b-a)/(|ca+d||cb+d|).
]
The displayed expression for C follows by dividing the two differences.
It is valid outside the old endpoint interval, so it is suitable for
a nonnested replacement. The w formula follows by subtracting C(q)
and C(p). A rewind changes both arm normalizations but their parent
contributions are still projected into the *same parent* target
coordinate. Common division by s² changes both widths by a common
positive factor, and the code changes the normalized target and
reflection cutoff by that same factor. A successful long rewind
covers the entire scaled parent height interval, more than necessary.
The old/rewind word parities and the swap of the long arm implement
the orientations in the two projection formulas. The supplies use
inward endpoints, and outer exclusions face outward; all search limits
can only decline additional offers. This audit checked those formulas
and the corresponding code structure, not every realized integer
operation of the heavy replay.

## Reusing an earlier response: no circularity

At a free parent a second visit may select an old hand whose relevant
alarm or cut has already been resolved. Let U_a be the complete list
of unresolved (alarm/cut,history variant) items at the **start** of
layer a, with U_0 the exact complement of the legacy replay.
`level(remaining)` freezes U_a in `open_flags` and clears `certified`;
no success is removed from U_a during that layer. Independently of
search order, `resolved` uses only the old-hand admissibility
conditions and excludes every cell that could trigger an item of U_a.
It cannot use a newly accepted response at the same layer.

The old hand has total length <=8 and genuine progress (a nonempty
word or a new menu), as enforced by Query traversal and checked in
`repeat_check`. For a monitored parent the same necessary inequalities
as the original inverse scan hold:
j > each initial active run, j+3 >= total length, and child rank
<= j-fee if positive. If a weak word is matched completely then the
initial active run reaches at least j, impossible; if its incomplete
suffix survives, the hand's charge is at least the number of matched
digits and at least one, giving the required child rank. A mismatched
word or an unavailable next digit is discharged. Nonmonitored
parents have no possible weak suffix with an allowed next digit.
This proves the old-hand rank condition used by reuse, not just a
geometric comparison.

The cell exclusions are conservative:
* Bit signatures are transformed by the child arm swap, so each is
  tested on the same physical arm as in the inverse scan. An
  untagged matching open item is never omitted.
* A tagged item's `hist.before` reduces its literal history to a
  parent-prefix requirement. The comparison checks the common
  suffix of the hand and history, then the underlying ordinary
  state at that cut. A partial menu is allowed only at the source
  boundary. -2 means impossible; -1 is not exclusion evidence.
* For residual history t, the actual parent shape must lie in the
  certified reach hull for t. Strictly disjoint closed hulls make
  the item impossible; touching bounds are not discarded.
* If t and the original inverse image's required history n are on
  the same physical arm, compare them at the same parent boundary.
  For unequal lengths the shorter word must be a suffix of the
  longer; the state reached by the longer at the aligned cut must
  lie in the shorter's start set. For equal lengths the start sets
  must intersect. The common-start proof is valid because every
  multi-start route converges after its first digit. Length-zero
  histories and the -1 sentinel are conservative. No exclusions
  between different arms are made by this test.

The cache key contains the entire list of blocked cell indices, the
row and rank bound. Hence a cached row can never add a cell excluded
in the current query. Query::donate still intersects the resulting
runs across **all** possible child ratio bins. Partial cuts are
removed by the original `trim` regardless of whether their
resolution is recorded; this extra removal is safe. Whole cuts
already resolved may be used only under the preceding response
rule. The cross sweep intentionally does not demand their removal
during reuse, but `repeat_check` independently checks every still
open whole cut (and all other open items).

The second-visit audit rebuilds matching labels directly from
literal rule strings, reduces history suffixes backwards, and
compares coexistence by traversing all possible starts of both paths.
It independently checks arm orientation, length and child-rank
bounds; it does not authorize any offer. Its pending list comes from
the same frozen U_a, so its validity also depends on exact extraction
of the initial complement.

A usable old-hand offer either is an ordinary safe step or points
back to an already proved response for any relevant triggering
item. The actual parent's rank, history and ratio preimage satisfy
that earlier check because the reverse scan was over *all* such old
hands, not merely a designated old strategy's chosen hand.
Following references without advancing necessarily strictly decreases
the finite layer number. If multiple items trigger, prioritize a
response at the parent; otherwise use the previously checked joint
protection, with the shared seven-history label for rules 6 and 9
when required. No layer-only infinite path or cyclic proof is possible.
The first-visit protection recursion is unchanged and cannot call
this layer-reuse test while strong duties remain.

## Progress, compactness, and boundary recovery

Let W be the sum of the fixed positive bounded edge weights of the
two actual rooted paths. A rewind is accepted only when the weight
of both new endings strictly exceeds that of both deleted endings,
computed from the same ancestor states. This is a strict increase
in W even if both raw path lengths decrease. Nonempty nested hands
increase W as well. References without moving terminate by the layer
argument, and empty moves can only strictly narrow a menu (at most
two consecutive moves in this chart). Strong local instructions,
when carried, strictly decrease rank. Thus a never-ending process
has W→∞. Since each weight is ≤31, the sum of the two path lengths
tends to infinity.

At every actual landing the two physical arm widths are comparable
by the positive chart ratio lower bound and bounded coefficients.
If one path length were bounded along a subsequence, its width
would be bounded below, since there are finitely many such words
and menus and their endpoint spans are positive. The other length
would go to infinity, so its width goes to zero by the uniform
continued-fraction cylinder estimate. Contradiction. Both lengths
therefore tend to infinity, not merely a subsequence of total length.

Extend each finite rooted G path arbitrarily to an infinite G path
(the finite padding lemma suffices). It need not obey the final
menu for this approximation: the ordinary cylinder of the finite
word already has diameter tending uniformly to zero. The fixed
target lies in the sum of the two menu convex hulls, hence its
difference from the sum of the arbitrary extensions tends to zero
as both lengths grow. No nesting of these cylinders is required.
By compactness of the product of the two finite-alphabet path
spaces, take a subsequential limit. The rooted finite-path exclusions
are closed, so the limit obeys all of them; continuity of the
continued-fraction values gives the target.

The generic perturbations do not remove the desired endpoint.
Each pair of finite words and menus determines its ratio from the
coefficient ratio and its normalized target as a nonconstant affine
function of the original height. There are countably many finite
configurations, including all finite rewrites, and countably many
tested boundaries. Perturb the coefficient ratio to avoid ratio-bin
boundaries, then the target to avoid the remaining boundaries;
the fixed entry band has a strictly positive margin. The same
compactness and continuity recover the original coefficient ratio
and target. This justifies the use of positive-length intersections
and the omission of isolated endpoint contacts. Finally, the
separate exact guard controls all noncentral positions; the all-2
padding argument gives the Lagrange sequence by blocks, with
increasingly long gaps. These are the same limit and gluing
arguments whether the finite construction is nested or not.

## Independent light checks

From the pinned chart, `check_invariants.py` independently enumerated
2,151 rooted ordinary graph states carrying the last four edges.
All 83 occurrences of the trigger origin with this memory (16 at
state8, 67 at state27) satisfy one of the seven histories even
without the old additional bans. This verifies that weakening the
guard and rewinding cannot create an unconsidered eighth history.

A distinct progress-ID DFA projects onto the 110-state specialized
residual machine (173 progress states, 457 transition checks).
All states reach the clean all-2 loop within 4 digits. Rechecked
87 ordinary shape edge inclusions, 24 ordinary/partial shape
inclusions. Among 5,398 literal weak-rank matching-prefix cases,
all rank-preserving implications hold; the per-state allowance
census agrees with the stipulated suffix/stock criterion.

`check_histories.py` compares `common` with independently tracing
both histories on every pair (97 tags plus the sentinel: 9,604
comparisons). It enumerates every legal word of length at most
8 at all 42 source states (273,562 hands), and compares the old
forward-cut `before` and reverse `reduce` predicates on all
2,891,801 potentially matching suffix pairs. They agree exactly
(2,758,535 impossible, 132,307 entirely inside the hand, 959
residual). The remaining 23,643,713 pairs fail the same direct
literal suffix comparison in both algorithms. These checks involve
no huge rank-table or closure replay.

Conclusion: I find no mathematical gap in the nonnested implication,
the prior-layer reuse rule, or the source history comparisons given
the stated finite hypotheses. The numerical completeness of those
hypotheses must be established independently before promoting the
claimed interval.

A separate `check_labels.py` also reconstructed all possible suffix
signature keys for the 11 old rule headers, and compared label
construction to the direct matching test used by repeat_check on
all 273,562 hands. The exact sets of triggered signatures agreed;
4,518,098 literal-suffix cases were checked, with 1,504,352 matches.
The nonmatching cases are ruled out by the same literal suffix
condition before inspecting origin states.
