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
