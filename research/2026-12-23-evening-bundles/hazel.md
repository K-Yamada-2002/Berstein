> Full source and exact receipts are in [hazel-source.tar.xz](hazel-source.tar.xz). Links in the extracted README refer to files inside that archive.

# Root-descendant gap and alternate witness; root-reachable repair
2026-12-23 evening (separate exploratory work from #111).

## New exact structural result

For the thirteen-ban Hazel language, let both original root prefixes
be (111111) and (1231) with marked digit 3. Two actual descendant
cylinders use literal prefixes
`111111231233111311` and `1231233211122213`, the latter restricted
to the next-digit pair 23. The previous fixed-row 13964 failure is
therefore physically reachable even from this specified root.
Both prefix lengths are even; inverse-CF shapes (76570/136633)
and (76094/282127). The physical width ratio is
0.11066676730537509722309526996138156501..., within the earlier
failure box. (The central marker is allowed to create a forbidden
word; each *outward arm* obeys the language.)

`physical-root-target-independent.py` uses direct forbidden-substring
tests, not the quotient automaton or prior width checker. For each
extremal tail it greedily chooses the alternating-lexicographic extremum
and verifies that the resulting context/parity cycle is legal forever.
The physical left first-digit hulls plus the whole right hull then
exclude a strictly open normalized band
(0.44911071279033903825696…,
0.55860860040834052034951…).
The corresponding absolute heights exclude
(4.31166847475830012364105…,
4.31166847476033368305725…) in this one descendant pair only.
In particular this local gap occurs strictly between the new guard
bound and prior verified endpoint.

A distinct descendant pair with prefixes `11111133332311312` and
`123111112211312`, each followed by infinite 2s, yields the exact
common point

```
 h=(4969903364970999294-22685904840*sqrt(2))/1152663606207762071
 =4.311668474759221141562765829089314689561….
```
It lies strictly inside the excluded interval, at least
(9.21017 × 10^-13) from either edge. All-2 legality is checked
with every forbidden word. The existing radius-52 guard for the
original root gives its Markov membership; arbitrarily long repeated
marked blocks, with 2 separators and increasing retained 2 tails,
give Lagrange membership because noncentral heights remain below
4.311667730243655665081344 while the marked heights tend to h.
This explicit point is new relative to the verified interval but
is not an interval extension. It also establishes that the genuine
fixed-row obstruction does not imply that the whole local excluded interval
is a gap of the original root sum; smaller genuine gaps are not excluded.

The search uses the prior chart only for fast candidate enumeration
(`physical-root-target.py`). It verifies the chosen literals
independently (`physical-root-target-independent.py` and
`alternate-witness-independent.py`); JSON files retain exact
fractions and can be reproduced without large tables. The alternate
witness's rational calculation is independently confirmed by its
quadratic expression and an integer square-root enclosure.

## Candidate transfer (not certification)

Map every new state to all compatible old Hazel states via the
reachable product automaton. There is one ambiguous new ordinary
state (35 maps to old 27 or 33). A new restricted state maps through
the restrictions of the compatible old ordinary states. Normalize
using the hull of each old/new language at the midpoint of the
new shape bound. Transform each old atom run into the physical new
coordinates, using the ratio of hull widths and reflected relative
orientation when needed. Candidate runs are either the union or
intersection over a conservative heuristic old-bin neighborhood;
the transformation is merely a floating initialization. Only exact
closure replay suffices.

The W155 D128 transfer-intersect candidate has 97,357,390 atoms
(fraction .907383). Intersecting with the previous sample36 seed
further restricts it. The W419 D208 exact chart (same precision as
verified old Hazel) has a transfer-intersect candidate with one-atom
inward padding, 385,535,384 atoms (fraction .817994); root 72461,
[75,91]/208 is completely present. The shape support remains the
same K6 S16 mask, because only W,D changed.

## Root-reachable collection

The previous incremental exact repair never removed a wanted atom
when its dependents were invalidated. This accumulates stale demands.
The new `incremental-gc.cpp` retains the existing exact sufficient
checker (same integer geometry and reverse dependencies), but
periodically starts a mark traversal at the fixed roots. If a live
proof block's target intersects a reached demand, it retains the
entire block and follows all of its captured child atoms. Blocks
unreachable by this traversal are garbage-collected; the wanted set
is replaced by the reachable set, reverse indices are compacted,
and the pending queue rebuilt from unproved reachable atoms.
The actual candidate mask is unchanged by collection, except for
the same prior heuristic deletions. No proof obligation supporting
the root is discarded, and no unproved demand is accepted.

Positive control: old verified Bud supplied as initial mask gives
167,825 atoms, 6,280 nonempty rows, zero failures using the original
integer verifier, with no shape mask. Receipt in `bud-control`.
The algorithm is not claimed to be complete; results on Hazel must
be independently replayed against the stronger conditioned checker
unless the old checker also accepts them.

No new closed Hazel table has yet been obtained.

## Preserve the old envelope while restricting the language

The old-to-new normalization transfer above discards much of the old
proof geometry. A separate product construction keeps it exactly:
each state is a reachable pair (new 13-ban state, old 11-ban geometry
state). The new component alone determines its legal digit transitions.
Each allowed transition is also the corresponding old-state transition.
Its normalized coordinate uses the old state's exact m,M and the
new state's validated shape interval; hence its tail envelope is
allowed to be wider than the new language's true hull. This gives
the same coordinate transformations as the old fixed proof and
reuses each original mask row unchanged (but only as a starting
candidate).

The ordinary tree's at_min/max shortcut must follow the original
geometry's first/last digit, not the first/last remaining new legal
digit. The new verifier reads geometry.mask, cross-checked against
the old language's edge masks. If an old extremal branch was deleted,
no remaining branch receives that shortcut. Ordinary tree traversal
otherwise uses only the new legal edges; partial restrictions still
use the original two-choice geometry, with the corresponding new
legal transitions.

The same nested-cover proof applies to these outer envelopes:
closed coverage selects a legal pair of new prefixes and a child
normalized band. Zero-length restrictions are possible at most twice
in succession, and the width-ratio bound stays away from zero.
Consequently both arms grow without bound, their old CF envelopes
shrink to the actual legal infinite CF values, and the covered
height is realized. No assertion that every original envelope
extreme is realizable in the new language is necessary. The
new-language guard and splice argument still applies to the
realized infinite values.

product/build.py generates 53 states (42 ordinary), 2,353,942
candidate rows, W419, D208. product/audit.py independently checks
5,801 raw legal 8-symbol contexts, all 17,403 single-digit suffix
transitions, 120 shorter continuations from the literal roots,
each old-envelope extremal tail's direct rational enclosure,
and the physical entry (the root's old envelopes remain the same).
Root 73299 [75,91]/208 covers both targeted ends, conditional on
closure. The root query alone passes in 3 visited nodes. This
one-step success is not a proof of closure.

incremental-gc-partial also supports dropping a failed lower
root atom and retaining the upper contiguous suffix, plus extracting
independently closed upper suffixes of the root even while unrelated
lower demands remain unproved. Any such extraction is still
subject to complete fixed-table verification.

## Resume and old-root donor preference

The root-reachable search now serializes live proof blocks as an
*exploratory* binary checkpoint. It stores parent target runs and all
captured donor runs, not just the deletion mask. The restore path checks
dimensions, validates rows and bands, skips any block whose target or
donor was removed after the checkpoint, reconstructs reverse dependencies
and then marks only the graph reachable from the supplied root.
The fixed-table verifier still independently replays the final output;
restored blocks are not proof evidence by themselves. An interrupted
Bud run saved 234 live blocks / 4,365 atoms; restoring them and finishing
produced 167,833 atoms, all 6,280 rows accepted by the old integer
verifier. Both the complete preferred-mask and forced-fallback Bud
controls also passed the original verifier with zero failures.

The preceding direct old-Hazel root certificate extraction from Dec22
had exactly the same physical band and old geometry as this new lower
extension's single upper root atom: old row 62405 [90,91]/208. Its
complete positive-control result has 83,745,537 atoms. We regenerated
its partial root-directed wanted mask through checkpoint 425,984
old queries (44,154,045 requested atoms), copied the rows into product
coordinates unchanged, and use this as a priority donor mask. A new
proof query first tries the preferred subset if its target is
contained in that subset; if that fails it immediately falls back
to the full clipped candidate, memoizing the failed preference for
that row. Every captured donor must still survive in the candidate.
This does not restrict the set of possible proofs relative to the
full candidate and does not change exact acceptance.

The single product root 73299 [90,91]/208, if completely closed and
replayed, binds to the exact inner physical interval
[4.31188977757390053371990878880804…,
4.31190535526932581741712360564069…].
The independent audit-90.json confirms it lies above the new guard
and crosses the old left bound 4.311899782449943131. This statement
is conditional: at the time of this section no new fixed table
has been established.

A separate direct verification (literal-point-height.py) avoids even
the generic radius-52 guard for the isolated all-2-tail witness:
only positions with digit 3 can have Perron height above 4.
Every such noncentral position in the finite literal word is evaluated
exactly in Q(sqrt(2)), and its height is strictly below the marked
height. This proves Markov membership directly. For Lagrange membership,
concatenate increasing-distance copies of the finite word with 2
separators tending to infinity. All digit-3 neighborhoods approach
one of the same finitely many literal configurations, while the
remaining centers have height below 4. Perron's formula therefore
gives the marked height as the limsup. This proof does not depend on
the ongoing interval search or any table.

## Closed kernel, local saturation, and fair queue

Each live-block checkpoint gives a finite directed dependency graph:
the target runs have disjoint block owners, and a captured donor run
requires every owner whose targets cover that run. If any captured
atom lacks a live owner, mark its user block bad, and propagate this
mark backward to every user of a bad block. The resulting unmarked
blocks form the greatest closed subset of the **recorded** proof graph.
This is not a completeness claim about all other choices of covering
moves. The output still needs fixed-table replay.

closed-kernel.cpp implements this extraction. On the complete Bud
positive control, all 9,010 blocks survive and its output is
byte-identical to the fixed table of 167,825 atoms, accepted by the
original verifier with zero failures. The partial Bud checkpoint has
no surviving block. The Hazel product checkpoint of 873,372 live
blocks had 469,884 directly missing dependencies and no surviving
closed subset; the later local saturation trial checkpoint of
1,021,925 blocks had 531,638 directly missing dependencies and likewise
no recorded closed kernel at that time. These are graph diagnostics,
not spectral exclusions.

The checkpoint's target-run mask and union of target and captured
donor runs can also be used as restricted exploratory candidates.
frontier-mask.cpp constructs these. At the selected main checkpoint
the latter had 42,577,280 atoms, about 10.1% of the broad clipped
420,547,358-atom candidate, while 25,292,625 atoms had locally proved
targets. Restoring all 976,825 live blocks with that smaller candidate
and pursuing local saturation reduced pending rows from about 280,000
to 227,527 in a 180-second trial, preserving the root. It did not
close within that trial.

The product physical entrance search product/find-entries.py enumerates
descendant literal prefixes of the fixed safe root, computes their
old-envelope physical ratio binding and rigorously inward absolute
height bands. It uses exact rational arithmetic after a preliminary
floating screening. Any found band is only a candidate until its
whole source mask independently replays. The unclosed active graph
already contains a candidate root run [80,91]/208 and other
descendant entrance candidates; this does not establish an extension.

Finally, the fair queue version preserves the existing FIFO order
through root-reachable garbage collection, dropping only unneeded
rows and appending any newly needed rows. Previous collection
re-sorted all pending rows by row number, tending to starve high
rows on large frontiers. The new version separately indexes owned
blocks (not all reverse users) for reachability and partial extraction,
and collects every 65,536 pops. These are scheduling and memory
changes, not changes to exact acceptance. The Bud forced-preference
fallback positive control also passes with this version.

The final query-splitting optimization records the exact Query's
uncovered normalized residual when a smallest parameter box fails.
When a multi-atom proof fails, the repair first separates the atoms
intersecting that residual from the other atoms (falling back to
ordinary bisection if the split would be trivial). Each group is
then checked anew, and an atom is only heuristically deleted after
its own exact sufficient check fails. Thus this changes search
ordering, not the acceptance conditions.

On the all-atom Bud positive control, fair repair without hints
needed 164,767 exact checks in 27.50 s; the residual-hint variant
needed 76,202 checks in 13.71 s, a 53.8% check reduction. Both
resulting tables passed complete replay with the stronger
conditioned integer verifier, obtaining 173,940 and 179,443 atoms
respectively. The older, weaker original verifier did not certify
one row of the latter output (record retained); the stronger
fixed verifier accepted every row. This explicitly separates the
different sufficient verification methods.

The recorded-graph kernel has a simple exact combinatorial
characterization. Let B be the finite set of live blocks. Any block
with a missing owner for some captured donor atom is incomplete.
For every complete block record the set of owners of its captured
donors. A subset C of B is mutually supported by these recorded
choices precisely when every block of C is complete and all its
owners lie in C. Iterating deletion of incomplete blocks and of
their users yields the greatest such C by induction: no mutually
supported subset can contain a block removed at any iteration.
The extracted union of target runs is then subject to fixed replay.

The frontier initial candidate has a distinct property: by retaining
every live target and every captured donor from the same snapshot,
it preserves every recorded proof obligation at that snapshot
(all 976,825 restored in this experiment). It is smaller than the
original candidate without relying on any conjecture or geometry
approximation. Later heuristic removals can of course invalidate
blocks and may make a different choice unavailable; a failed
restricted search does not exclude a solution in the full candidate.

## Rigorous outer-hull obstruction in the old-envelope coordinates

Preserving old geometry opens fake coordinate regions: e.g. new
state 18 (context 1312112) lacks the formerly legal next digit 3,
so its true minimum is higher than the old hull's minimum. This
can be diagnosed without a search. For normalized old-axis coordinate

    f(z;m,M,r) = (z-m)/(M-m) * (1+r M)/(1+r z),

f is increasing in z, decreasing in m and M, and increasing in r
for z inside the old envelope. Thus an outward interval for
all attainable normalized new-axis values is obtained by plugging
the new true minimum's lower bound into upper old m,M and lower
r, and the new true maximum's upper bound into lower old m,M
and upper r, clamping to [0,1]. Reflect the second interval if
required. The total normalized sum's outer hull is bounded by
evaluating (x+lambda y)/(1+lambda) at the axis hull endpoints and
the two endpoints of the ratio bin. All arithmetic is exact
rational; the script independently checks 142 new-language
extremal-tail enclosures by direct raw forbidden-word legality.

An atom extending outside this outward total hull cannot have a
uniform complete row cover. If it is disjoint from the hull,
even its whole interior is unreachable for the corresponding
abstract row parameters. This is an obstruction to that row
encoding, not to the true spectrum.

| candidate deletions | total | atom extends outside hull | disjoint |
|---|---:|---:|---:|
| original product | 146,242 | 109,375 | 103,607 |
| clipped product | 24,059 | 3,397 | 1,395 |
| later frontier-hint snapshot | 10,477 | 35 | 7 |

The original product's failures are overwhelmingly genuine
old-envelope overhang; the clipped candidate removes most of
that straightforward obstruction before exact search. The
remaining local saturation difficulties are not explained just
by first/last hull endpoints. The exact check is in
product/classify-hull.py; compressed frozen deletion logs are
provided so the counts can be independently regenerated.

The exact outer-hull criterion also gives safe necessary pruning
of the full candidate for future searches (product/prune-hull.cpp).
It rounds the independently computed axis bounds outward to the
integer Q grid, projects with outward integer rounding, and removes
only height atoms that extend outside the resulting box. It removes
6,741,891 atoms from the original 427,530,055-atom product mask
(420,788,164 retained), and a further 461,409 atoms from the
heuristically clipped 420,547,358-atom mask (420,085,949 retained).
The target root band is unchanged. Unlike the sampled clip, these
particular removals are mathematical necessary obstructions for
a complete uniform height atom in the old-envelope row.

# Dec23 evening Hazel work: outcome snapshot

**No new interval has been proved in this round as of the frozen checkpoint.**
Do not interpret active proof-block counts, candidate root bands, or deletion
logs as a fixed closed table or spectral gaps.

## Rigorous mathematical findings

- The previously diagnosed fixed-row 13964 obstruction can be attained by a
  literal descendant of the original marked root. Left prefix
  111111231233111311, right prefix 1231233211122213 with next-digit 23
  restriction. The normalized outer-union gap is
  (0.449110712790339038…, 0.558608600408340520…); in physical height
  (4.311668474758300123641…, 4.311668474760333683057…), width
  2.0335594162e-12. This is only the restricted descendant pair, not
  the whole sum or either spectrum.
- A distinct literal descendant yields the exact common L/M point
  (4969903364970999294-22685904840 sqrt(2))/1152663606207762071
  = 4.311668474759221141562765829… strictly inside that branch gap.
  Direct algebraic verification of all eight noncentral digit-3 positions
  shows a minimum marked-height slack >0.017801999. The remaining
  digits have height below 4. Repeated marked-word blocks separated
  by increasing runs of 2s prove Lagrange membership, independently
  of the general guard. This establishes genuine branch switching,
  not filling any whole interval.
- Exact true-new-hull bounds in the old coordinates classify 109,375 of
  146,242 original product deletions as provably impossible uniform
  row atoms. The clipped product reduces these to 3,397/24,059; the
  later restricted frontier snapshot to 35/10,477. A sound integer
  necessary pruner eliminates 6,741,891 of 427,530,055 original
  candidate atoms. None of these is a spectral gap.

## Methods and controls

See METHOD-CHANGES.md for the distinct changes, and REPRODUCE.md for
regeneration. In particular the old-envelope product preserves coordinate
geometry while restricting to the new language (53 states, raw audit
5,801 contexts/17,403 edges/120 early continuations/116 old extrema).
The root 73299 [90,91]/208, if closed, would bridge the previous left
endpoint, with lower 4.31188977757390053371990878880804… before inward
decimal rounding. All old/new geometry and entry checks are separate
from the live closure search.

Root-reachable GC, live-block checkpoint restore, greatest recorded
closed kernel, old-root donor preference/fallback, frontier saturation,
fair FIFO, and failure-residual-guided grouping each have positive
Bud controls. The final grouping optimization halves wall time and
reduces exact checks 164,767 to 76,202 on that full-mask control;
both stronger fixed replays accept all rows. The older weaker verifier
does not certify one row of the hint result, explicitly recorded.

## Continuing search

The most useful frozen candidate is the smaller product frontier:
42,577,280 candidate atoms, root only the single highest bridging atom.
At its later 131,072-row-pop hint checkpoint, 1,024,687 live blocks
prove 28,941,173 local atoms, with 178,595 pending rows. The greatest
recorded closed kernel is still empty; no spectral interval can be
claimed. The exact restart archive contains the candidate, chart,
geometry and shape masks, matching snapshot deletion list, optional
later deletions, binary proof-block checkpoint, and independent verifier
source. It is private exploratory working state, not a proof certificate.

A later run should continue this checkpoint, monitor root preservation,
and replay every row independently if closed. If the restricted
frontier root is dropped, resume the larger clipped product mask
or try a different actual physical descendant entry. Do not infer
a gap from a failed restricted search.

The frozen archive was independently unpack-tested, its file SHA256
manifest verified, and its checkpoint actually restored with the
matching deletion list: 1,024,687/1,024,687 blocks, precisely
28,941,173 active atoms and 178,595 pending rows. This is a verified
restart state, not a verified spectral interval.
