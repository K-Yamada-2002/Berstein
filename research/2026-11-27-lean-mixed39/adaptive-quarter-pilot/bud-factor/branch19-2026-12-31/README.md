# Branch-19: monotone protection-bank extension (31 December, draft)

The previously accepted Lean interval is unchanged. This is a continuation of
the 29–30 December finite/partitioned certificate. No numerical registry,
figure, main branch or upstream is changed.

## An actual obstruction in the acceptance workflow

The 28 December high-rank direct/hybrid acceptance left 19 selected row
witnesses unresolved. Their existing geometrical trees fire duties missing
from the old 4,487-entry protection bank. Recomputing all geometric trees
needlessly discards accepted work. We use a conservative extension of the
bank instead, requiring a **joint** protection certificate for every new
whole-atom duty list, and exact inclusion of every old bank duty.

[HazelBankMonotone19.lean](source/HazelBankMonotone19.lean) proves
`bank_extends_check_sound`, `long_hybrid_tree_bank_mono`, and transport of
the normal ranked and ordinary certificate predicates. This proves in the
kernel that previous accepted donor/tree checks remain valid if every old
bank membership remains available. It does **not** imply bank readiness or
recursive protection for new jobs. Both are still necessary premises of
the existing interval implication. A duty may not be silently removed,
nor may two duties be protected by incompatible separate continuations.

## Completed actual checks (first bank extension)

The independent C++ emitter enumerated the 26 exact missing whole-atom
root jobs from the previously selected 19 high-rank witnesses. The already
pinned protection emitter with total length 16 and short-duty cutoff 4
found seven root jobs. The native Lean protection checker accepted all
seven, with **3,871 recursive trees, 184,727 boxes and 681,618 donors** plus
rank discharges checked on demand. Its missing-child control rejected.
The exact original 4,487-root bank and the seven separately accepted new
roots are disjoint; the new bank has 4,494 roots. The bank-inclusion
checker accepted it, and deleting an old carrier made it reject.

The exact original geometric traces, rather than substitute geometry,
give the following five newly accepted high-rank covers:
* rank 13: 351624, 386398, 386401;
* rank 14: 879164, 984676.

All five passed the extended-bank Lean hybrid-only checker (same original
selected trees), and the old bank rejected rank 14 row 879164. All earlier
accepted local witness checks transport by the new kernel theorem.
The high-rank selected safe count is therefore 87,801/87,815, conditional
on the exact preceding geometry receipts and combined joint protection
evidence. Fourteen high-rank rows remain unresolved. The generated new
bank and recursive proof archive are not a full certificate. The actual
root/checker/trace hashes, exact IDs, output logs and smaller selected
traces are in [receipts/bank](receipts/bank/pins.json).

## Reproduce the bank step

Use the fixed #127/#138 row/chart/first-rank/flag inputs and exact toolchain
pins from the 26–30 December guides. Restore the original whole-atom
bank; the [new roots](receipts/bank/high-protect16.success.jobs) are the
actual seven accepted from the [26 requested jobs](receipts/bank/high-extra-jobs.txt).
The original protection C++ emitter generates a proof DAG at limit 16
and cutoff 4; run the corresponding previously verified
`protect-long-native rows chart first19 full-flags trace success.jobs 16`.
The same emitter output can include successful child jobs of failed root
attempts; the acceptance checker verifies every included job. A C++
success alone is not credit.

Append the seven disjoint accepted root entries to the original bank
and sort by (row, atom); retain each duty's original ordering. Verify
the SHA-256 and run:

```
lean --run source/HazelBankExtensionReplay19.lean old-bank new-bank 4487 4494
lean --run source/HazelHybridFlagOnlyExtended19.lean full-flags new-bank \
  receipts/bank/rank13.orig-unresolved.trace \
  receipts/bank/rank13.orig-unresolved.plus7.safe.ids 4494
```

Use the same for rank 14. The flag-only trace parser has an explicit
expected bank size; neither its successful count nor the bank-inclusion
test replaces the pure mathematical bank readiness and recursive
certificate checks. The original geometrical tree's row identity and
trace binding are required. Native recursive acceptance and interpreted
Lean bank/selected flag checks are executed checkers, not kernel
reductions of every large data file. All kernel theorem axiom logs
contain only standard axioms (no sorryAx).

The new extended recursive replay source also accepts an explicitly
specified shape mesh while checking the same canonical real box;
it has been elaborated, but no acceptance is attributed to it yet.
The rank-6 regular-trace replay is underway; only complete BATCH
receipts will count.

## Versioned disjoint witness batches

[HazelVersionedWitness19.lean](source/HazelVersionedWitness19.lean)
proves the **complete conditional interval implication** with a finite
list of earlier banks. The exact ranked and ordinary ID partitions are
unchanged. Each witness batch identifies its bank by a checked index;
each earlier bank is checked for inclusion in the same final bank.
The proved bank monotonicity transports those accepted witnesses into
the final certificate. The recursive, residual, width, base, root and
guard conditions are not weakened. This eliminates the need to replay
already accepted normal trees each time the protection bank grows.
All eleven final 29–30 December proof sources were independently
re-elaborated before this theorem; [rebuild logs](receipts/rebuild/)
and [axiom log](receipts/HazelVersionedWitness19.log) report no sorryAx.

The rank-6 local geometry replay is now complete: **616,495 / 616,495**
exact rows passed the native Lean checker. The disjoint partition
contains 614,481 direct-clear, 1,422 bank-protected and 590 repaired
safe witnesses, for **616,493 / 616,495** selected safe rows.
A new 194-row C++ repair attempt emitted 193 witnesses, and every one
passed the pinned long-hybrid Lean checker (18,099 boxes, 69,218
donors). The missing two IDs are 835341 and 1116484; alternative
all-pairs / refined mesh searches did not close them. These are
incomplete sufficient certificates, not spectral gaps. The exact
partition, ID and trace binding, and acceptance log hashes are in
[rank6/aggregate31.json](receipts/rank6/aggregate31.json).
The original bank, first-rank pack and flags are unchanged.

A further whole-atom protection root at (210983,202) passed the same
native recursive checker: 316 checked trees, 9,660 boxes and 40,436
donors. Extending the 4,494-entry bank to 4,495 entries passed the
bank inclusion and deletion control. No further complete ordinary
row is credited. In particular, the joint duties at (333985,174)
and (368762,33) failed the S=16 search: two independent single-duty
proofs would not establish the joint obligation. The 12 unresolved
ordinary rows remain. See [bank receipts](receipts/bank/).

No new Lean interval endpoint is claimed.

## Recursive job batches and exact on-demand rank discharges

The original recursive replayer uses a set of already accepted job
headers **or** checks a rank discharge on demand. A finite-list-only
assembly must account for those successful on-demand cases. Merely
joining the listed tree headers is not enough.

[HazelRecursiveMerge19](source/HazelRecursiveMerge19.lean) proves that
independently closed recursive job batches compose at the same fixed row
table, rank grid and flags. Overlapping keys retain a checked tree,
rather than requiring all child jobs to be checked again. Its combined
interval theorem uses both independently checked normal batches with
versioned banks and the merged recursive batches.

[HazelAutoDischargeAssembly19](source/HazelAutoDischargeAssembly19.lean)
then states the full implication using the exact semantic alternative
of the native checker: a listed recursively checked job or a
nonzero-rank job whose whole duty list prunes to empty. The new theorem
proves that such rank discharges cannot hide empty forbidden words, and
that every accepted nontrivial remaining duty has an actual whole-atom
tree. It retains the final bank's uniqueness and membership in the
finite list of checked jobs, and all other interval checks. The
proofs are kernel checked with only the three standard axioms.
See the [axiom log](receipts/HazelAutoDischargeAssembly19.log).

### Exact native receipt binding and complete bank join

[HazelAutoReceiptTransport19.lean](source/HazelAutoReceiptTransport19.lean)
proves equality of the pure direct-discharge predicate and the native
checker expression. It proves that a hash set of the prior streamed
accepted headers has exactly the same membership as that prefix list;
a checked cached short or long recursive tree transports to the final
batch predicate. The long donor length cap is monotone up to the fixed
combined limit of sixteen. Header identity, nonempty duties, the
actual tree, exact canonical box and checked target band are still
required. Explicit rank-discharge headers have their own pure check.

[HazelBankBindingFast19.lean](source/HazelBankBindingFast19.lean)
checks the matching joint (row, atom, complete duty list) identities
through an exact hash-set join, with a separate prerequisite that the
listed job ranks agree with the common effective grid. Its soundness
and the [bound full interval implication](source/HazelBankBoundAssembly19.lean)
are kernel checked. There is no separate unchecked membership oracle.
The [actual bank-root replay](source/HazelBankRootReplay19.lean) passed
**all 4,495 joint roots**, matching 19,855 previously accepted headers
(17,780 unique job keys) from the three original whole-atom phases
and the two new accepted whole-atom batches. Removing all headers
carrying one selected root made the check reject. The independently
read pinned first19 stream agrees with every recorded job rank
(17,377 distinct atoms, all present; zero mismatches). The existing
native recursive checker already checks that rank identity on every
accepted header. See [exact header and input pins](receipts/bank-binding/header-pins.json),
[rank comparison](receipts/bank-binding/extract.log), and
[Lean replay](receipts/bank-binding/bank-root.lean.log).

### Exact grid reconstruction from the same first-band records

[HazelGridWriteOnce19.lean](source/HazelGridWriteOnce19.lean) proves
that the checked write-once byte-array fold preserves every earlier
rank assignment; its effective lookup has range at most 19 and agrees
with every first-band atom. The forward and backward first-grid
statements are exact, with the converse requiring the validated
band endpoint bounds. A second proof,
[HazelFirstRecordGrid19.lean](source/HazelFirstRecordGrid19.lean),
relates the rank-local set! fold and the recursive grid's atom-write
stream from the same record list. Every first-band atom read from the
rank-local array has an actual corresponding source record and an
atom write. The mathematical fold composes across record chunks.
These are semantic bridges to the native parser operations, not a
claim that every byte of the large file was reduced in the kernel.
The rank-local first-array identity and successful checked byte-grid
initialization/writes remain explicit hypotheses.

## A structural simplification: unreachable unconditionally deleted atoms

The difficult normal coverage conditions included atoms which the
chosen physical path cannot ever enter. In an accepted selection,
every fired landing duty must belong to the destination's duty list,
and validity explicitly excludes empty duty words. A flag with
`s=0` and an empty word fires for **every** arrival at its marked atom
and gives an empty duty. Such atoms can therefore never be selected
destinations. This is an invariant proved from the already checked
selection, not an assumption about the image of the continued-fraction
map.

[HazelLiveNeed19](source/HazelLiveNeed19.lean) removes precisely these
unconditionally deleted atoms from a normal source target.
[HazelLiveAtoms19](source/HazelLiveAtoms19.lean) proves that a selector
starting in a live atom remains live, and proves the full interval
implication from live normal coverage. Root flags are still checked
empty; recursive protection, the full flag census, exact residual
complement, width tests, physical path, and height guards are retained.
Closed live-atom endpoints are retained, including shared boundaries.
[HazelLiveAssembly19](source/HazelLiveAssembly19.lean) combines the old
full normal witness predicate with the new exact live-target predicate
by a checked disjunction, so all earlier full-tree receipts still
apply. Exact ranked and ordinary ID partitions and bank versions
remain checked. The proof logs contain only standard axioms.

**Actual results:** the last difficult rank-6 row 1116484 had a
remaining uncovered normalized band entirely in its unconditionally
deleted atom 206. The other atoms 193, 194, 196 and 205 are checked
by the new live-target native replayer, with 27 donors in one box.
The two rank-11 and eleven rank-13 unresolved first-band rows have
no live atom at all. The exact native [empty-target replay](receipts/live/live-empty-high31.lean.log)
parsed all **5,945,479** first-band records and checked these 13 exact
row/rank identities against all 106,158 flags. The theorem
`empty_live_first_witness` permits the trivial empty covering tree.
Of the 12 ordinary unresolved rows, eight pass immediately using the
live-target tree; a further three pass after locally grafting
replacement donations. Thus only 1095431 remains unresolved in the
ordinary selected coverage and only 272309 among the high-rank subset.
The old full coverage receipts are not retroactively relabeled; see
[actual live receipts](receipts/live/).

### Local geometry graft and exact refined ratio mesh

For the other rank-6 row, 835341, retain every safe old donor, recompute
the exact remaining target intervals, and graft new donor trees into
the affected original leaf boxes. Merely searching again from the
whole row had repeatedly failed. Refining both the shape and ratio
mesh, with all original ratio coarse knots fixed, closed all 90
local subproblems for that row. Interpolation between original fine
ratio knots is exact integer floor interpolation, so the new checker
does not change the chart or any landing/rank constraint.
[HazelRefinedRatioReplay19](source/HazelRefinedRatioReplay19.lean)
checks the refined rational partitions, exact canonical root and full
original first-band target, then calls the same pure long-hybrid checker.
The actual independently built native replayer accepted row 835341
with 4,707 boxes and 9,543 donors at shape mesh 512 and ratio factor 64.
See [acceptance](receipts/refined/rank06-repair-graft31.lean.log) and
[exact trace/checker pins](receipts/live/pins.json).

Together with 616,493 preceding full safe rows this closes all
**616,495 / 616,495 rank-6 local witnesses**: 616,494 full checks and
one explicitly live-target check. This is not yet acceptance of the
complete nineteen-rank interval. The exact earlier full-target
aggregate continues to list 1116484 separately, as intended.

Rank 5 also progressed: the first four 100,000-row lanes have exact
full geometry acceptance, with further geometry and safety replays
ongoing. The first 684 targeted rank-5 long-hybrid repairs passed
(20,684 boxes, 113,774 donors). The current partial exact aggregate
is [here](receipts/rank5/aggregate-rank05-31.json). No new Lean
interval endpoint is claimed.

### High-rank completion and the last ordinary obstruction

The remaining rank-13 row 272309 also passed the exact full-target
refined-ratio native checker after a local graft (111 boxes, 288
donors). In total **all 87,815 exact rows of ranks 10–19** now have
accepted selected witnesses under the full-or-live normal predicate,
including 13 vacuous live-empty rows. See the [last actual replay](receipts/live/graft-rank13-S512-F64.lean.log).
The ordinary target remains **405,591 / 405,592** safe under this
predicate. Row 1095431 has a tiny local residual after conservative
safe-donor search, even at shape mesh 1,048,576 and ratio factor
16,384, and after exact GMP rational coordinate projection. The last
remaining untrusted fixed-point interval has width 494/(208·2^40).
These are failed sufficient searches, not an exclusion from either
spectrum, and no success is attributed to them.

Rank 5's first 500,000 geometry rows are also covered by complete
native BATCH receipts. A further 604 long-hybrid repairs were accepted
(17,410 boxes, 102,672 donors), making 1,288 accepted repairs total
at the 500,000-row checkpoint. The partial safe count at that
checkpoint was 499,865. See [aggregate](receipts/rank5/aggregate-rank05-31.json).

The next 135 rank-5 replacements also passed the native checker
(4,025 boxes, 20,425 donors), so the first 500,000 rows now have
complete full-target geometry and selected safe witnesses. The
newer exact aggregate includes further disjoint ranges. The last
ordinary row's tiny residual is not a mathematical exclusion, and
none of these local milestones updates the Lean spectral endpoint.

### Final 31 December rank-5 checkpoint

The two additional native geometry lanes accepted every completed
BATCH through the first 600,000 rank-5 rows and the next 55,000
rows. The second lane timed out on its final 5,000-row batch;
no partial prefix was counted. The exact geometry total is
**655,000 / 766,884**.

A new [mixed refined normal replayer](source/HazelRefinedMixedReplay19.lean)
accepts a tree only when its exact root target equals either the
original whole first-band need or the exact live need; it then calls
the same pure long-hybrid checker on that selected need. Combining
the successful replacement traces on a common exact refined mesh,
the native replayer accepted all **498** new repairs (497 full
targets and one live target; 17,744 boxes, 84,377 donors).
See [actual mixed replay](receipts/rank5/rank05-finalmix31.lean.log)
and [disjoint final aggregate](receipts/rank5/aggregate-rank05-live-final31.json).
The resulting selected safe rank-5 total is **654,954 / 655,000**:
654,953 full and one live. Forty-six geometry-accepted rows still
lack selected safe witnesses, and 111,884 first-band rows have not
yet completed geometry replay. No new Lean interval endpoint is
claimed. All work is confined to the draft; main, numerical
registry/figures and upstream are unchanged.
