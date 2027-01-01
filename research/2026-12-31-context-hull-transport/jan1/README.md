# Alternative recorded proofs and B7 continuation, 1 January 2027 JST

**Candidate only. No new interval, spectral gap, or Lean claim.**
Base for this continuation is draft PR #201 head
923088f9e415458deae5b16583fd32231f785b82. The currently established
classical interval begins at 4.311350055452570359. The B7 candidate's
twenty guarded physical root bands connect conditionally down to
4.301922980815770948; the finite geometric cover is not closed.

## Recovered wave 9 and exact controls

The private checkpoints through wave 8 and the partial wave-9 checkpoint
were restored with their full archive SHA256 checks. The complete wave-7
and wave-8 merged cache digests reproduced exactly. The remaining 134,144
wave-9 rows (1,939,541 atoms) were checked against the unchanged complete
wave-8 mask. The independent partition checker verified all 859,073 rows
and 11,905,827 demanded atoms, 619,374 deleted atoms, no unprocessed
rows. The wave-9 mask retains 427,557,102 atoms in 2,534,950 rows.
Its twenty root guards independently recheck and their exact inward
conditional union is unchanged. The wave-9 merged dependency digest is
eb1fa496892f0344659be23104a3774b499d55d6dd807350d3c1f2e262164c3f.

The incremental wave-9 completion checkpoint is
`B7-wave9-complete-incremental.tar.zst`, SHA256
`b785cd8e643e730de2e6e82c864ea830d95c9ff48890640c070d45febc7f0621`.
Restore it after the wave-9 raw partial archive from the previous README.
The incremental archive includes the second raw fragment, the next mask,
partition audit, root audit and the expected merged digest. It is not a
covering theorem.

## AND-OR proof-choice fixed point

Every complete captured parent-row proof supplies the required donor
spans for each requested *accepted* parent atom. A parent atom is
eligible under a candidate mask precisely for this recorded choice when
it is touched by the proof and every corresponding donor span lies in
the current candidate. A different old record may provide another
eligible proof of the same parent atom. For an atom, choose a *single*
eligible complete record, never splice together partial coverage from
different invalid records. All parent atoms with at least one eligible
record give a monotone decreasing operator on subsets of the candidate.
Its greatest fixed point contains every subset closed under these
particular recorded choices. This does not exhaust possible legal
continued-fraction extensions or different covering proofs.

All 9 historical layers after wave 9 have 5,828,907 records and
695,216,416 captured spans. The synchronous independent-choice iteration
retains 249,984,626; 204,686,386; 61,312,710; 3,759,914; 94,729;
1,641; 5; and finally zero atoms. A separately implemented row-grouped
asynchronous iteration using std::bitset reaches zero in six sweeps,
then stabilizes, with byte-identical empty masks. Thus **none of the
all-recorded-choice kernels close**, not even with access to every old
record. This is a computational obstruction to using these exact old
proof choices, not an obstruction to a fresh geometric proof. The
400 deterministic tiny hypergraph tests compare synchronous outputs
against explicit per-atom enumeration.

## Alternative root demands and raw cache layers

For each demanded parent atom, find any eligible recorded choice; trace
every corresponding donor span. If none is eligible, request a new
exact local proof and do not demand the surviving fragments of the
invalid record. A zero repair list for a root-demand set would be a
candidate for an independent full geometric replay on that set.
Unprocessed atoms and incomplete receipts are never accepted.

Matched full wave-10 control on exactly the same wave-9 mask and roots:

| method | active atoms | repair rows | repair atoms |
| --- | ---: | ---: | ---: |
| old newest-only traversal | 248,923,565 | 774,867 | 7,536,620 |
| alternative traversal | 245,561,313 | 712,898 | 6,794,950 |
| minimum static dependency-footprint alternative | 245,561,313 | 712,898 | 6,794,950 |
| alternative traversal with wave-9 raw fragments instead of merged cache | 245,561,313 | 712,898 | 6,794,950 |

The last three wanted masks and repair lists match byte-for-byte. The
minimum-footprint heuristic incurs more query work but did not change
this transitive demand. No full merged cache is needed for the newest
wave once the old proof options remain accessible: fresh raw receipts
are complete on their own accepted target atoms and *do not* assert
untested atoms. The older records continue to provide choices for other
atoms. This avoids constructing a multi-gigabyte duplicated merge at
every wave.

### Monotone alternative-bank compaction

For each record and parent atom, if the current frozen mask excludes a
required donor span, that recorded option can never revive under a
further **subset** mask. Discard that option (and parents absent from
the mask) and clip every remaining capture to the union of eligible
parent atoms. This preserves all complete currently viable options and
their exact donor dependencies; no geometric weakening is made.
The original restored layers remain reconstructible from their prior
hash-pinned archives. The C++ filter uses std::bitset; the second full
streamed audit uses independent four-word bit masks and compares every
retained clipped capture exactly. The 200 random small-graph controls
also compare both alternative and minimum-footprint root demands before
and after compaction.

## Wave 10 (primary and selective rescue)

The alternative demand pass uses the same actual B7 true hull chart as
wave 9. An interior preference erodes **one atom on either end** of a
connected donor band only in the first locally-current tier, then falls
back to the ordinary locally-current and entire frozen donor table.
No actual legal move is excluded. On a matched wave-9 pilot of 53,856
target atoms, this reduced later damaged accepted parent atoms
(from 1,384 to 1,285 among those surviving the later frozen mask) and
reduced distinct captured donor atoms from 596,982 to 560,667, at the
cost of 7 fewer local acceptances. Every accepted pilot target independently
replayed with exact geometry. This is a choice-quality heuristic, not
a guarantee of globally stable closure.

Wave 10 primary pass complete across two exact disjoint fragments:
712,898 rows / 6,794,950 atoms, 393,894 deleted. Before deeper rescue the
candidate contains 427,163,208 atoms and its twenty physical root
guards recheck. **An independent exact geometric replay of every single
primary retained parent target** accepts 659,721 rows / 6,401,056 atoms
with zero failures against the same frozen wave-9 donor mask. That
does not certify a stable subset of the later candidate.

A rescue pilot ranks initially deleted donors by their retained wanted
parent-atom incidences across captured proof choices. Counts can overlap
and are not counts of distinct affected atoms or guarantees of repair.
The top selected failed atoms are checked at depth 10 with finer shape
split S=32 against the identical frozen wave-9 donor mask, not a
speculatively restored table. Any completed accepted rescue parent
receives its own independent exact check. The physical end condition
remains the full closed cover and guard concatenation.


### Further controlled donor choices

A deterministic wave-10 pilot on 41,244 demanded atoms compares no
extra preference, one-atom interior restriction, and preference for
atoms surviving 2 or 3 synchronous recorded-choice sweeps. All five
variants independently verify the same 38,955 accepted atoms. After
the primary wave-10 mask, globally available rank-2-first choices
have 799 damaged future-live parent atoms vs 830 for the control, but
550,877 distinct donor atoms vs 447,356. The rank preference does not
give a compelling footprint improvement; simply increasing preference
complexity is not assumed useful.

A separate exact **same-hull positive extension** rule avoids testing
redundant neighboring ratio bins at deterministic-digit states. When
both arms' normalized extrema are exactly preserved by a nonempty
ordinary extension, the physical hull widths, width ratio and the
entire normalized height coordinate are unchanged, except reflection
when the left outward parity flips. The child shape range is still
checked. The original closed parent ratio bin suffices: for all its
ratios, the unchanged ratio lies in that same closed bin, including
the endpoints. No zero-digit move is introduced. The B7 literal chart
and geometry mask have eight such forced-digit states
(9, 10, 12, 25, 26, 28, 39, 40); all actual legal digits are in the
geometry mask, and the endpoint flags for a positive ordinary
extension require a forced path. The independent verifier implements
the same-hull check separately, using the exact child shape comparison.

On a held-out 78,000-atom sample involving these eight forced states,
baseline and new identity rule independently accept 71,453 and 71,451
atoms. Four former failures are accepted and six former successes are
not accepted with the changed search order; all four are also accepted
by the original independent verifier, so this is not evidence of a
new impossible-to-old-checker class. Importantly the chosen captures
have 1,020 damaged future-live atoms vs 1,193 in the baseline after
the primary wave-10 mask, and 481,744 distinct donor atoms vs 498,190.
This is a useful alternate capture choice on forced-state geometry,
not a proof of interval extension or improved local completeness.

The selective high-impact alternate replay checks all 8,192 targeted
previous failures (6,357 rows). It restores 1,469 atoms; all 1,469
pass the separate exact geometry checker. The combined raw records
are clipped by accepted parent atoms and the entire final partition
is independently audited: 712,898 rows, 6,794,950 atoms, 392,425
deleted and 6,402,525 accepted with no unprocessed work.
The wave-10 final candidate contains 427,164,677 atoms. The twenty
physical entry guards still have exactly the same conditional
union [4.301922980815770948,4.311817639275288707].
The raw proof-capture file SHA256 is
70ffeb8336f7058611e00b05cc9799b3cc11d3945e2dbcfa45a83550d934d41f.
The final mask SHA256 is
64b875947655cec26af2ded5002687dab2dc97be37b12247e173ff34a83fb127.

The full independently validated bank compaction is also tested at
the real root chain: the compacted bank's wanted and repair files
are byte-identical to those of the uncompressed alternatives. No
candidate was modified while validating these equivalent representations.

## Checkpoints for a fresh run

The monotone proof-choice bank at wave 9 is a faster substitute for
reconstructing all prior giant caches. It is tied to the fixed B7
true hull chart and frozen wave-9 candidate and may only be used for
subsets of that mask. The private archive is
`B7-bank9-monotone.tar.zst.part-00` through `part-11` (in order).
Combined SHA256:
`79f239eff5c7c8333c6286bbda56e5ade757a4c3d4e6c086aa87d5923055162f`.
The decoded size is about 10.5 GB. It contains per-layer independent
equivalence receipts, the actual candidate and root data, and an
archive-wide SHA256 manifest. The alternative-root-demand full
control matches the original unfiltered cache exactly. The older
checkpoint route remains available if this convenience archive is
not accessible.

Wave-10 fresh raw proof records, both primary fragments, the exact
rescue, final candidate, all partition and independent geometry
receipts, root guards and file digests are in
`B7-OR10-complete.tar.zst` with SHA256
`640a39e59eaae3b444acfccfb128443afb58480c39552fa5533db722cfb22f95`.
It has been saved durably. Restore bank9 first, then wave 10 over the
same scratch root, and verify both member manifests. There is no
need for a merged wave-10 cache: the lookup order is
`or10/final-raw bank9/9 bank9/8 ... bank9/1`.
The new source-and-receipt archive includes discovery/check tools,
bounded replay scripts, controls, and these manifests. Restore
the earlier #201 source archive first for the common geometry code
and chart setup. Use the pinned repository (including the R13 old
chart) as the `repo` link. A closed root demand must still be
checked independently on the final wanted mask; no interval or Lean
claim follows simply from a checkpoint.

