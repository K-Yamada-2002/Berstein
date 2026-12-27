# Dependency-aware recheck of an auxiliary-hull candidate

This is a candidate-generation and local-proof-reuse method. No global
closure or interval is asserted. The R13 geometry, root, true-language
guard and old auxiliary endpoint morphism are from the 27 December
afternoon structural draft. The old main numerical interval is unchanged.

## Why a cached local proof can survive narrowing

Fix the chart, shape/ratio partition, move repertoire, and a frozen
adopted-atom table T. Each accepted query recursively covers the entire
closed shape/ratio parameter box by finitely many closed subboxes. In
each box it subtracts guaranteed parent intervals furnished by child
bands. A donation depends on the availability of child atoms, not on
the existence of other unused child atoms. For an ordinary donation,
intersect the child-band runs over every possible ratio bin (with
orientation and shape-cell transformations). For a conditioned donation,
take the intersection of guaranteed parent-space unions over all
possible ratio bins, each with the parent ratio constrained by that
child bin. In the second case a finite covering chain in every bin
suffices. The exact inward inequalities remain true if the recorded
child atoms are retained and other atoms are removed.

The capture routine records a conservative subset of each used donor
run: it narrows the interval to integer child atoms whose guaranteed
parent projection still covers the part consumed by the donation.
For the conditioned case it records a covering chain in every bin.
All covered parent subintervals are positive-length closed subintervals;
a finite union covering the interior of a closed atom covers its
endpoints as well. Therefore a row's local proof remains valid on any
narrower donor table retaining every recorded child atom. A failed
whole-row query is not a proof; the recorder rolls it back. When a
candidate row is trimmed, the new retained band is the union of the
final successful whole-band query and all individually successful
singleton restorations; concatenate their captures. This proves that
retained band against the *frozen* T, not the already-narrowed table.

The local implication does not establish that the new narrower table
is closed. Check all its rows against the retained donor masks by
reusing a recorded proof or redoing the query. A conservative closed
core can additionally be computed by reverse propagation: any row
without a recorded proof or with a missing donor starts tainted; taint
every row depending on a tainted row. Untainted rows form a closed
candidate under those particular proofs, but the whole-row taint may
discard valid sub-bands. Require a fresh independent full-table replay
and root/height/infinite-tail arguments before recording an inclusion.

## Finer invalidation per parent atom

A whole-row cache is conservative: a donor used only in a small part
of the required height interval can invalidate the entire row. In
`trim-atomcache.cpp` additionally record the parent atom range
[floor(pmin/Q),ceil(pmax/Q)) for every consumed positive-length range
[pmin,pmax], where Q is the fixed integer scale. For an ordinary
donation this is recorded for every needed child-bin span; for a
conditioned partner chain, for every used piece of that bin. A parent
atom surviving the trim is reusable if **every recorded donor span
whose parent range meets its interior** remains in the new table.
For any fixed parameter box and any interior height of that atom,
the original successful covering uses some recorded consumption
containing the height; its donor span remains, with identical geometry.
The closed-set argument gives the endpoints. This is a sufficient
reuse rule, not a geometric exclusion of invalidated atoms. Failed
proof attempts are rolled back, and valid singleton restorations are
unioned with the retained part exactly as for the row cache.

For a future fully incremental implementation, reprove only invalidated
atoms against a frozen narrower mask, retain all records relevant to
the unaffected sub-band, and append successful new proof records.
The updated table must monotonically narrow, with an exact partition of
all current demands into reused or rechecked atoms. A new candidate
must still undergo independent global replay. The pilot here does not
implement the global atom-selective update loop.

## Measured round 3 and controls

- Frozen round 2: 474,198,209 atoms in 2,627,968 rows. All rows were
  checked, 2,371,867 fully retained, 256,101 trimmed, 1,346,493 atoms
  removed. 4,276,611 queries, zero empty rows and zero restored atoms;
  1,222 seconds measured with concurrent work. Round 3 has 472,851,716
  atoms. The physical root row 757117 retains all 187 atoms; independent
  physical endpoint replay preserves the conditional overlapping band
  [4.311711948234197...,4.311815649256003...] but this is not an interval
  proof without closure.
- Recorded all 2,627,968 row proof records with 154,585,802 donor spans.
  Exact mask membership of every span gives 2,263,237 reusable rows
  and 364,731 invalidated rows (13.9%); no unseen rows. This selects a
  much smaller next-round workload. The reverse whole-row core is
  empty: all rows tainted and root distance 3 from initial invalidated
  rows. This does not exclude an atom-level core or alternative donors.
- Matched 80-row small control, including the physical root: 14,327
  old atoms, 66 deleted; every retained row (14,261 atoms) independently
  replayed using only its 4,668 recorded donor spans. Deleting the root
  dependency list makes the independent check refuse the root, while
  the other 79 pass. The original full-round capture used the previous
  unused global diagnostic counters; the small controls and subsequent
  rechecks use thread-local counters. The full round is an unclosed
  candidate and must not be represented as a final verified table.
- On the same 80 rows, attach parent atom ranges to each capture and
  compare against **actual** round-3 narrowing. 13 whole rows would
  require 2,433 atoms rechecked under the older rule. The new selective
  condition invalidates only 842 atoms, sparing 1,591 (65.4%). All
  13,419 untouched atoms were independently checked **against round 3**
  using only their recorded donor spans. All 80 queries passed. This
  is actual local proof reuse, not an estimate of full-table speedup.
- A matched 120-row sample of 317 old removed atoms did not regain any
  through a finer S32 mesh and total move depth 12 on the same frozen
  round-1 donor table. Mere additional depth was not sufficient in
  that control.

See the exact machine-readable receipts, source, and restart notes.

### Round 4 and the mixed-cache next check

Round 4 completed the exact 364,731 invalidated-row queries against
frozen round 3. 86,553 fully retained; 278,178 trimmed, deleting
1,494,333 atoms (2,199,696 queries, 810.5 seconds measured). The
new candidate has 471,357,383 atoms and the same 187 root atoms.
The independent physical root projection again passes, conditional
on global closure. Scanning the latest row proof records from the
two rounds gives 339,989 invalidated rows and 2,287,979 reusable
rows (no unseen rows). There is still no accepted global closure.

Round 5 uses the finer parent-atom capture format on this exact
next target set against frozen round 4. The converter
`atomcache-to-row.cpp` merges parent-labelled spans into the
older conservative whole-row interface; `cache-mixed-targets.cpp`
accepts newest-first A: (atom-labelled) or R: (whole-row) caches
and selects only invalidated current atoms. Tiny test: one missing
donor span invalidates one parent atom instead of all three;
exact conservative conversion yields the same whole-row invalidation
as before. This is a restart/selection tool, not an independent
interval verifier.

### Full actual mixed-cache selection after round 5

Round 5 completed all 339,989 selected rows, 259,603 trimmed,
1,147,010 atoms deleted, 21,367,111 parent-labelled donor spans
captured. Exact partition audit has no unfinished rows. The
candidate now retains 470,210,373 atoms; still all 187 conditional
root atoms, with independently verified physical projection.
The full mixed-cache scan over all 2,627,968 rows and 197,256,362
captured spans has no unrecorded rows. In the 339,989 rows with fine
parent-atom captures, 38,687,625 atoms would be rechecked by the
coarser whole-row rule; the actual narrower mask invalidates only
11,885,066 of them, sparing 26,802,559 (69.3%). The older whole-row
captures add 15,253,009 target atoms. Total next targeted atoms:
27,138,075 across 302,729 rows, instead of 53,940,634 under whole-row
invalidation, a 49.7% reduction of next demands. This is the actual
exact dependency invalidation scan, not a matched runtime speedup
or a completed global selective recheck. The follow-up must prove
these demands, preserve unaffected subband dependency records,
and finish with a fresh independent all-row closure and physical
root/height argument.

Restart round5 mask and exact selected atom targets:
SHA-256 f4b03f209f6cfb73d5e15af9cd7b4f90937a2048035705c7599114c49cae8743
for the archive; individual file hashes in r6-manifest.sha256.
