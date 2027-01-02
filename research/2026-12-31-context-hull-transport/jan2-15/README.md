# B7 wave 14 and adaptive exact traversal (2 January 2027, 15 JST)

**Exploratory continuation of draft #201. No new spectral interval,
gap, or Lean claim.** All new local proofs use the exact frozen
wave-13 candidate from the previous run. Its chart/geometry and
mask hashes are unchanged. The actual root guards and logical
soundness of the conditional successor table still require global
closure.

## 1. Literal entrance pair provenance

The 8192-grid reachable shape mask from Jan 1 stored only the
union over all literal roots. Retain instead a 40-bit set labelling
the two oriented arms of the 20 actual original guarded roots.
An ordinary transition (r\mapsto1/(d+r)) propagates every seed
label along the entire closed image of each fine cell; a zero
menu preserves the shape and propagates labels to the specified
chart state. Actual shapes inherit their literal entrance label.
The two arms must have labels from the same original root, with
the two orientations exchanged on canonical swap. Thus a source
box can be omitted if the union of possible labels on one arm
has empty intersection with the exchanged union on the other.
This only supplies a necessary reachability invariant, not the
assertion that every remaining pair is simultaneously attainable.

The fine mask has 71,995 marked cells. The independent integer
cross-product checker verifies all 40 seed placements (direct
continuants), 293,362 transition checks and 73,110 exact closed
projections to the 64-cell proof mesh. Among 2,869,636 coarse
state/shape pair cells passing the old separate-arm test, 7,941
fail the paired label test. All whole state pairs remain possible
in this relaxation. In the current demand, 333,133 target rows
have a state pair with at least one excluded coarse subcell.

The independent label hull construction intersects every labelled
fine cell with the coarse proof cell; its min/max hull is stored
separately per label. 64,105 labelled hulls, of which 6,960 are
strictly smaller than the unlabelled hull, were verified with a
separate inverse scanning formulation. At a failed elementary
leaf a proof may partition the required paired domain into one
closed hull rectangle per matching root label orientation. The
producer drops contained rectangles; the independent implementation
tests all distinct rectangles. Every valid physical pair lies in
at least one such rectangle; testing the hull is an outward
relaxation of the actual labelled support.

## 2. Matched negative controls

Select 1,024 target rows, 15,331 atoms, stratified over state
pairs with the largest fraction of excluded coarse pairs. Both
the original separate-shape and paired-label verifiers run against
the same frozen wave-13 mask and target/donor ordering, S64,
depth8. Both retain 15,126 atoms, delete 205, exactly byte-identical
delta files. The paired result passes the independent arithmetic
replay on all 1,021 nonempty accepted rows. Thus this extra
necessary condition is real but did not improve this matched
sample. It is not an argument against other forms of correlated
reachability.

A 189-row/205-atom pilot on precisely those failed atoms compares
the previous fine-partition/singleton/history verifier, with
paired labels already enabled, versus additionally partitioning
by the label hulls. Both delete 203 and retain two; the label
hull method records zero successful extra partitions. The
existing fine-division method supplies those two local rescues.
This is a bounded negative result for the new condition, not an
impossibility proof. It motivates a different optimization.

## 3. A single traversal with monotonically shrinking target atoms

The previous producer selected one first failing leaf at a time,
deleted its intersecting target height atoms globally, and
restarted the whole recursive shape/ratio proof. Even if many
subboxes had already proved a larger target, this repeated them
from scratch. Keep instead a global thread-local set of active
parent atoms in one recursive traversal. On reaching a concrete
residual that cannot be proved by the fixed local geometry
procedure, delete all active atoms meeting it. At entry to each
subsequent subbox intersect its inherited residual with the
current active atoms. Every already proved box covers a superset
of the final active atoms; a later deletion cannot invalidate
its proof. At a failing leaf each finally active atom is covered,
since any atom meeting its remaining residual was deleted.
The two closed children cover the original source subbox, so
induction on the finite subdivision tree proves the retained
atoms against the same unchanged frozen donor mask.

The capture record of each coverage step is clipped to final
active parent atoms; every surviving atom retains all dependency
spans associated with its proof. Dropping parent atoms cannot
add donor dependencies or invalidate prior coverage. As before,
each deleted atom is subsequently tried individually against
the same frozen table and can be restored only on a successful
ordinary local proof. The exact partition auditor checks all
captured atom scopes and the independent arithmetic checker
replays the actual accepted geometries separately.

Matched stress pilot: 189 rows/3,265 original target atoms
(the rows with failures in the matched label test), same binary
with adaptive mode off/on, same frozen mask and target list.
Both delete 205 atoms, retaining 3,060, byte-identical delta.
Producer proof-query counts fall from 594 to 394; measured
geometry elapsed time 113.227s to 65.3497s (42.3% less, shared
machine load not controlled). The adaptive accepted set passes
all 186 nonempty rows/3,060 atoms in the independent verifier.
The full wave-14 continuation uses this proof representation
on the second disjoint fragment, not a change to the mathematical
target or the chart parameters.

## 4. Input state and first fragment

Wave-14 demanded list: 384,818 rows/1,701,816 atoms, exact
hash from Jan 1. First fragment runs the prior S64/depth8
producer under a bounded 1,500s geometry budget: 197,354
rows/875,043 processed, 56,152 deleted, 818,891 retained,
2,557,211 dependency spans. The exact unprocessed remainder
is 187,464 rows/826,773 atoms. No unprocessed row is credited.

While the live writer was running, an independent geometry
replay was started on complete records only from a byte-prefix
snapshot of dependency files. It independently accepted all
112,960 nonempty rows/506,208 atoms. The snapshot is checked
to be a subset of the final exact retained atom list before
counting it; incomplete records at the snapshot boundary are
ignored. This is an independent scheduling optimization, not
a change to capture or verification semantics. The second
disjoint fragment uses the adaptive producer against the SAME
frozen candidate, and is verified independently.

## 5. Canonical finite rational source histories with paired labels

The H2 companion research suggests a more precise test for
actual rational shapes. If a literal seed is a rational strict
interior shape with canonical finite CF digits ending in >=2,
appending a digit prepends it to this canonical list. Thus the
canonical digits of a candidate shape have the canonical seed
digits as a suffix, and the additional digit word (reversed)
is determined. Test every possible seed suffix, and propagate
its ordinary word through the chart NFA with epsilon closure
before, between and after each nonzero digit. This permits
overlapping root suffixes: no uniqueness assumption is needed.
An independent implementation expands both finite CF word
variants and tests their raw literal root prefixes by backwards
NFA replay. The two produce identical full oriented seed-label
sets on 13,336 exact rational controls (all reduced q<=96 plus
legal short root extensions), 20,619 nonempty state memberships.

When an audited singleton shape and ratio bound force a finite
opposite denominator range, enumerate all reduced p/q candidates
as in the previous exact singleton test. Instead of admitting
any opposite history that separately reaches its state, require
one pair of matched literal root labels. Both implementations
retain every label of every matching seed and include all zero
menu paths. An omitted candidate cannot represent an actual
two-arm rooted history. This is an exclusion of the local
parameter box, not an exclusion of spectral height.

On 1,024 actual failed wave-14 target rows (135 ordered state
pairs), the probe tests 78,174 selected coarse source boxes with
a singleton arm. The old full unlabelled denominator and finite
history test eliminates 78,057. Of 117 remaining boxes, the
label-matched test eliminates **104**, leaving 13. All 104
were checked independently with the other history arithmetic;
every one gives old=0, new=1. The 53 distinct parent row/atom
targets implicated by these local exclusions were then tested
in two full exact geometry lanes, differing only in labelled
finite history. Both retain one atom (independently verified)
and delete 52, with byte-identical delta. Thus the stronger
physical-domain theorem removes many individual abstract boxes
without yet closing additional full parent atoms on this pilot.

## 6. Completed full wave-14 primary partition and replays

The adaptive second disjoint fragment completed all 187,464
rows / 826,773 atoms in 727.505 geometry seconds, 58,310 deleted,
768,463 retained, 2,603,591 dependency spans. Combining the two
fragments gives all 384,818 rows / 1,701,816 atoms,
114,462 deletions, and 1,587,354 retained tested atoms. The
partition auditor accepts the complete partition, zero
unfinished. Independent arithmetic replays of all retained
atoms, disjoint checked identities:

| fragment | snapshot accepted | remaining accepted | failures |
|---|---:|---:|---:|
| original primary | 506,208 | 312,683 | 0 |
| adaptive primary | 391,245 | 377,218 | 0 |

Both snapshots were exactly verified against the final accepted
lists, and both remaining accepted lists match their explicit
independently checked-ID files byte-for-byte.

The primary candidate has 426,363,865 atoms. Exact clipping
and physical root arithmetic still give the same 21-band
conditional union [4.301922980815770948,4.311817639275288707].
Of the previous 4,795 literal-entrance donor atoms one is
removed. It fails a bounded direct rescue but need not be
resurrected: recapture the actual literal entries on the new
candidate, giving 4,796 donors in 95 rows (231 captured
spans). All 2,943 original literal entrance atoms pass the
independent checker on the full new candidate and on exactly
this thin captured donor mask. This is again conditional on a
globally closed donor subset; no interval follows from entry
replay alone.

## 7. Heuristic alternative selection in the root demand

The old newest-first traversal uses the first intact recorded local
proof for each demanded parent atom. It can repeatedly choose donors
whose own available records are broken, even when an alternative
complete proof would avoid such donors. Prepare an exact one-step
*support mask*: a live atom is marked if at least one whole recorded
cover has all of its donor atoms still live. This is not closure, only
an optimistic exact structural score.

For every newly demanded atom, scan all intact alternatives, preserving
each complete record separately. Minimize lexicographically the
incidence count of donor atoms outside that support mask, donor atoms
not yet demanded, and total donor atoms. Ties keep newest-first order.
For speed, accumulate each span's scores as a difference array on the
parent atom range, then use one linear prefix scan per record. Counts
can include duplicate incidences and do not claim global optimality.
After selecting the winner for each atom, collect every donor span
of that record meeting its parent atom. No parts of different proof
records are combined for a single atom. Unsupported parent atoms
remain explicitly marked for repair.

This changes only which valid recorded proof is selected. The resulting
mask is audited by the separate bitset exact combinatorial checker
from Jan 1, verifying root and frozen-mask containment and intact record
coverage of every nonrepair atom. It does not obviate independent
geometric replay. A synthetic case is designed in which the newest
record demands an unsupported atom but the older complete record
does not; then deterministic random combinatorial controls test
record-level coverage. A full matched comparison to the already
archived wave-14 newest-first demand will measure whether this score
helps the real bank (it could worsen transitive demand).

## Reproducibility archives (primary checkpoint)

Exact source and compact receipts are in `parts/jan2-primary-source.tar.zst`,
SHA256 `aa8f3814e6f3e503c9bc1eac58088b38c40151ad196df1232b414a79c901ed8e`.
Unpack into a scratch directory and verify the included
`MANIFEST.sha256`. The full primary raw proof/mask checkpoint
has SHA256
`2d4eb5ae6c8039cdac3059da9c3cc4fe62e8173dfd80e5363d1c227ef7360ebe`.
All 56 member files were verified directly from the compressed
archive. See `wave14-primary.MANIFEST.sha256` for the exact
full-mask and raw-fragment receipts. This is a checkpoint
overlay on the previous wave-13 raw banks, not a standalone
interval certificate.

## 8. Final wave-14 checkpoint including bounded selective rescues

Count lost donor incidences in the current wanted set across all
complete recorded proof alternatives (8,331,412 records /
560,845,489 spans); all 114,462 primary deletions are referenced.
Use the highest-incidence 8,192 atoms as a selective rescue target
against the same immutable wave-13 mask. The exact labelled
finite-history/fine-partition pass completes 5,537 rows/6,297
atoms within its bounded run, restores 737 independently checked
atoms and deletes 5,560; 1,895 targets remain unprocessed. Its
independent geometry replay accepts all 722 nonempty restored
rows/737 atoms, zero failures. A separate expensive moving-band
lane tests only 79 rows/85 atoms from the 2,048 highest-incidence
targets before the bounded run ends; 35 prospective atoms include
19 already restored by the verified fast lane. The 16 unique
prospective atoms did not complete an independent identity
receipt within the bounded replay; none receives credit.

After combining only the verified 737 rescues, the partition is
complete: 384,818 rows, 1,701,816 tested atoms, 1,588,091 accepted
and independently checked geometry atoms, 113,725 deletions and
**426,364,602 total candidate atoms**. The 21 exact clipped
physical root guards and conditional union are unchanged.
All 4,796 thin literal-entry donor atoms remain in the final
mask (a superset of the primary candidate). No global closure.

Final mask SHA256:
`527417facfbc5698804f1d59f412e7b572e2a03cf8b1241ae7983d142c1ba293`.
Final raw dependency bank:
`36a25948486e794ccef3cc7fd6bdad8a919b7fb246129568ce6284cfb2784647`.
Final delta:
`f5b470e8e662fb2391c975a690f26f2d8c0d9c220fc2e4ded1b1855529e351fb`.

The final overlay compressed SHA256 is
`a88fdb82d178d16128a0b30594866e4b103883302342d464251555c18c421835`.
Unpack `final/B7-2027-01-02-wave14-final-overlay.tar.zst` over
the restored primary archive, verify the overlay manifest, and
run its `combine-or14-rescues.sh`. The resulting raw bank and
mask must match `or14/final.sha256`. The exact primary archive
contains both disjoint primary fragment captures; the overlay
contains the independently verified rescue captures and the
reported but uncredited moving receipts. The combined mask is
a candidate for the next repair, not a certified table.

The whole-recorded-choice diagnostic was bounded and stopped
after its first completed exact pruning round: 426,363,865
primary candidate atoms to 256,895,851, not a fixed point.
No existence/nonexistence claim for a globally closed subset.

## 9. Scored selection controls and performance limit

The crafted synthetic case avoids one immediate repair by
choosing the complete older proof; 200 seeded random combinatorial
controls pass the independent record-coverage check. Repair counts
improve/equal/worsen in 42/142/16 cases. The full real matched
control over the previously archived wave-14 starting mask,
roots and record bank did not reach a terminal mask within
the bounded run and was stopped to prioritize the exact next
repair. The one-step support scan completed, but the dynamic
all-alternative scoring has a substantial performance cost.
No real repair-count improvement is claimed.

A second, static score variant memoizes the winning intact record
per live atom on first visit to each row, using unsupported donor
incidences then total incidences, with newest-first ties. This
drops the changing-demand score and avoids recalculating choices
when revisiting the row. The same 200 synthetic coverage controls
pass, with 40/140/20 repair-count improve/equal/worsen against
newest-first; no completed full real run. These are two explicitly
heuristic proof-choice methods, not proof certificates.

Final source supplement in `final/jan2-final-source.tar.zst`,
SHA256 `d3a4f6c2f52f224ac3b7cb324b89330ef5cc2e49d716e16518eeffae4e60e966`,
contains the memoized source, the synthetic controls, bounded
real scoring/closure logs, and final replay commands. It is an
overlay on the primary source archive. The next repair
extraction uses the previous exact newest-first implementation.

## 10. Exact newest-first memoization (prepared for next run)

As a separate speed improvement, cache the first complete valid
record per live atom of a row on its first visit. Validity depends on
the frozen candidate and record alone, not on the root worklist.
When more atoms in that row are demanded later, select their cached
winning record, and add its spans in the same record and span order
as the old newest-first traversal. This preserves every choice,
including ties, and every queue insertion; induction on the worklist
therefore gives the same demand and repair lists. The new source
`next-demand/root-repair-newest-memo.cpp` and seeded tests preserve
the exact old semantics on 200 random graphs, byte-identical
demand and repair masks, plus the crafted alternative case.
No full real speed or memory comparison is asserted yet. This
memoization does not use the heuristic scored choice and can
be tested against the archived exact old demand in the next run.

The conservative next-wave attempt from the fully independently
checked primary mask, using all 4,796 new literal-entry donor atoms,
ran under a 1,200-second deadline but did not finish. Last logged
progress: 7,670,000 recorded-choice queries, 226,088,097 currently
demanded atoms and 462,123 queued rows. The process returned timeout
status 124; no final demand or repair list was emitted, and the
separate final audit was not started. The partial log is diagnostic
only. For the next session restore the **final** wave-14 mask and
complete raw bank from the primary archive plus final overlay,
verify `or14/final.sha256`, copy the preserved root target spans,
and run `next-demand/replay-demand.sh` as documented. The optional
newest-first memo implementation must first reproduce the archived
wave-14 demand byte-for-byte in a full real matched control before
its performance is credited. The final exact local-cover checkpoint
is not lost, and no partial demand is treated as a proof of closure.

Elapsed session approximately 86 minutes (2 January
2027, about 14:58–16:24 JST including archive restore, independent
parallel research, compilation, actual geometry/demand calculations,
and exact replay). The primary geometry timer was 1,500.87 seconds,
adaptive geometry 727.505 seconds; independent replay times and
bounded rescues are recorded separately. No interval/Lean update.
