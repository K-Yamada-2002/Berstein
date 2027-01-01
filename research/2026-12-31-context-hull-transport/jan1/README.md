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

## Wave 11: whole primary replay, targeted second fallback, and root clipping

The preselected-choice variant first determines the newest viable
record per parent atom by a sequential pass over the bank and then
follows only selected records on root demand. This is an exact
implementation accelerator for the same static newest-first selection,
not a different mathematical criterion. Its 200 tiny per-atom tests
pass. On actual wave 11 it selects 253,792,852 parent atoms before
traversal; its wanted and repair outputs are byte-identical to the
standard alternative traversal. The run took 608 seconds with
simultaneous IO and computation, so no wall-clock speedup is claimed.
The simpler alternative traversal is kept for the next actual wave.

Wave-11 demand is 243,990,304 active atoms, 600,512 repair rows and
3,831,313 repair atoms. Primary local check uses the exact same-hull
positive-extension option, S=16, depth 8, with the audited B7 true
hull/geometry and no additional undocumented shape mask. All primary
retained targets independently pass: 546,972 rows, 3,531,645 atoms,
zero failures against the exact frozen wave-10 donor mask.
There were 299,668 primary deletions.

An alternate high-impact rescue selects 8,192 deleted atoms from all
previous viable-record incidences. The first S=32/depth-10 exact
identity pass accepts 1,170; the second S=32/depth-12 ordinary pass
on only its 7,022 failures accepts another 213. Both groups
independently pass with zero failures against the same frozen donor
mask. Combining the disjoint proof receipts gives exactly 1,383
rescued, 298,285 final deletions, 3,533,028 accepted, 600,512 rows,
3,831,313 demanded atoms, and no unprocessed work.
The final candidate retains 426,866,392 atoms.

One atom (index 8) was eliminated in physical-root row 234491,
original band [4,132]. It is **not** silently counted as accepted.
Intersecting that root with the actual remaining runs gives
[4,8] and [9,132]. All 21 resulting physical root bands independently
recheck their strict guards. Their exact connected conditional union
remains [4.301922980815770948,4.311817639275288707]. The candidate
still has no closed cover.

The complete wave-11 archive `B7-OR11-complete.tar.zst` has SHA256
`7cd09967f81e1298af6967d9924b87d235594832778ea4dc20376cb50cad4974`.
It contains the whole primary and both rescue receipts, the final raw
capture layer and mask, clipped root list, all exact partition and
geometry receipts, and immutable predecessor/member hashes.
Restore after bank9 and OR10, and use lookup order
`or11/final-raw or10/final-raw bank9/9 ... bank9/1`.
For roots use `or11/roots.targets`, not the old unsplit targets.

### Independently reviewed proof scope

The identity rule is justified only for the audited literal true hull
chart and geometry, whose SHA256 are
`234ecac7aad11dd68db34bec27656eef48d0b791b9e72cb2e7872a3b4f21f3db`
and
`2e489b1e90468dbf40d1d54de8365f5fb34baf7e0c9d43dcd7b549f96025eb29`.
An independent reviewer checked every geometry bit equals the actual
legal transition mask and that exactly eight states have forced
positive-digit extensions. If both extrema are preserved, a
positive ordinary extension is a genuinely forced path. With parity
bits e_x,e_y and old relative sign s, the child sign is
s XOR e_x XOR e_y and parent normalized height is the child coordinate
reflected precisely when e_x=1; the exact physical ratio is unchanged.
Thus the same closed original bin is valid, including ratio 1.
The shape image is the ordinary denominator-row Möbius map, certified
inside the child's shape bracket. Parent-atom capture clipping records
the whole required integral donor sub-band, even when only a fractional
part of a parent atom is covered by this individual offer.

The reviewer also checked the AND-OR logic: each input record must
already certify **whole** accepted parent atoms; merely having a
touched bit is not enough without that invariant. Successful query
rollback and the complete immutable partition/capture audit establish
this for the actual receipt pipeline. Compaction clips only parent
domains, preserving every required donor span of viable options under
future subset masks. We added explicit binary-file size divisibility
checks to reject truncated 1–3-byte tails. The audited B7 chart and
geometry hashes are pinned and WAVE_SHAPE_MASK was unset.
Final geometric closure and exact physical root guards remain mandatory
before upgrading the interval ledger.

## Wave 12 and preparatory next demand

With the exact split root list, wave 12 asks for 498,168 rows /
2,539,317 repair atoms. Its exact local identity pass and complete
partition audit have 230,116 deleted atoms, no unfinished rows.
Independent exact replay of every accepted target (443,502 rows /
2,309,201 atoms) passes with zero bad atoms against frozen wave 11.
The final candidate has 426,636,276 atoms. Its 21 physically guarded
entry bands remain intact, and the exact inward conditional union
is still [4.301922980815770948,4.311817639275288707]. A repeated
all-recorded-choice kernel after wave 11 (including rescue) still
empties after eight strict sweeps: smaller repair counts alone do not
establish convergence or a geometric impossibility.

The durable private checkpoint `B7-OR12-complete.tar.zst`,
SHA256 `22b89f2c102db92b503521c521b4fa0a890df05c8349f5750882c90e1962b266`,
contains the exact final raw primary receipt, accepted-target independent
replay, mask, root list and audits. Restore after bank9, OR10 and OR11.
The lookup order is
`or12/repair or11/final-raw or10/final-raw bank9/9 ... bank9/1`.
Use `or12/roots.targets`. These are candidate-state checkpoints only.
The full interval remains unproved.

## Transfer of the coupled moving-band overlap lemma from H2

A fresh method, distinct from depth or bin tuning, was suggested by
the verified H2 local proof in draft #195
(`research/2026-12-31-two-core-continuation/jan1-context/moving-band-lemma.md`).
Under a common parameter box where each donor is admissible for all
possible ratio bins, a connected graph of moving donor bands with
uniform pairwise overlaps gives a connected pointwise union. Bound
only two exterior endpoints, rather than first intersecting each
donor's inward band over all parameters. This can certify a fixed
target band even though the individual fixed inward projections do
not overlap. Exact shared-source difference arithmetic uses

    F_r(x)-F_r(y) =
      (x-y)(1+r m)(1+r M)/((M-m)(1+r x)(1+r y)).

The positive numerator/denominator quadratic factors in the shape
parameter r admit exact Bernstein coefficient-ratio bounds; weighted
sums of the four pairwise differences compare interpolated donor
boundaries. Reflect the right orientation and combine both arms with
the same source width ratio. Pairs whose valid donor ratio bins or
source parameter domains do not match cannot be combined.

We traced the actual failed B7 root atom (row 234491, atom 8) against
the *frozen wave-10 mask*, using the exact S=16/depth-8 checker.
The first failure is a residual in the parameter leaf
(left shape indices 0–1, right 14–15, ratio cuts −9536 to −9535).
The ordinary positive-extension-only depth-6/8 bounded pilot found
no additional inward coverage. Including exact allowed terminal
restriction-menu landings after a positive ordinary extension gives
seven eligible moving donor intervals. The independent checker
reconstructs literal transition/menu legality, continued-fraction
maps by reciprocal folding, exact outward ratio-bin containment,
every donor band and both directed overlap inequalities by an
alternate Bernstein evaluation at endpoints and midpoint.
The complete residual of width 5.340423416992752e−7 in parent
normalized coordinates is covered, compared with only
5.268228235051312e−12 from the fixed inward intersections.
This exact seven-band/six-edge local certificate is
`moving-pilot/corrected/1/result.json`, separately checked by
`audit-moving-b7.py` with exact integer-floor shape cuts. It is **not** a complete proof of the parent
atom; it applies just to this fixed parameter leaf, with donor
membership conditional on the same frozen candidate chart.
Initial other high-impact discovery pilots are not credited as
verified examples; the exact claim below is limited to these
corrected leaf certificates.

The externally audited receipt can be converted into a *pilot-only*
leaf certificate whose input is bound by the exact chart and frozen
mask hashes. Its proof-builder injection checks all required donor
bands still lie in the table and records every such dependency.
It subtracts only the certified interval from the leaf residual.
This is a way to test additional local proofs, not a general theorem
that arbitrary user-supplied leaf certificates are sound. The
ordinary original proof code is otherwise unchanged.
A future generic checker must verify the moving-band inequalities
and all parameter/domain constraints itself (or independently audit
every supplied receipt), not trust unchecked leaf override text.

The first certified moving override advances to the next failing
leaf. On right-shape indices 15–16, same ratio slot, another
independently audited seven-band chain covers its entire previous
residual, width 1.7657079725862645e−6, compared to inward-only
5.245587982961052e−12. The proof-builder then passes these two leaves
and reaches a different ratio subbox. These results show a real
non-parameter addition to the local cover mechanism. They do not
restore the old root atom to later monotonically pruned masks:
doing that would require all new donor proofs against the relevant
later candidate, plus complete closure/guard replay.

### Corrected exact shape cuts and repeated moving-proof reuse

An implementation review caught that the first discovery pilot used
unrounded rational shape interpolation, whereas the C++ proof box
uses integer-floor interpolation in Q-scaled coordinates. The earlier
numeric receipts are superseded, not credited as proofs. Both the
discovery and independent arithmetic scripts were corrected to use
exactly the C++ integer-floor shape bounds, and all five previously
successful leaves were reconstructed and independently audited
(`moving-pilot/corrected/1` through `5`). All five still cover
their *entire* previously failed leaf residual. Their strict additional
covered widths are approximately
5.3403707376e-7, 1.7657027280e-6, 3.9337351027e-7,
1.2266912777e-6 and 2.4587220337e-6 in normalized physical
height coordinates. The first two moving donor families can be reused
at neighboring shape/ratio subboxes; the three following exact leaf
closures used previously discovered moves, with no new path enumeration.

The externally audited corrected certificates, with exact frozen mask
and chart hashes, are used together on the original single failed
root atom. The trace passes all five leaf residuals, then fails at the
sixth (left grid indices 1–2, right 15–16, ratio slots −9536 to −9535).
Thus the whole root atom remains **unproved** even on frozen wave 10.
The sixth leaf's direct coupled chain at the original grid has no
gain. Splitting its parameter box into the four exact S=32 subboxes
and reusing candidate moving bands certifies the full previous
residual in three of them; the fourth is not fully covered. The common
fixed portion provable across all four is approximately 1.196635897e-6
of the residual 3.690393214e-6. Parameter partitions are exact
closed integer-grid boxes, not sampled points. Further subdivision
or new overlap choices are a concrete next route. All successful
moving-leaf claims are conditional on the specific frozen B7 donor
mask and **not** a full closed covering theorem.

## Prepared alternative-demand wave 13, not a new deletion pass

After complete independently checked wave 12, the exact alternative
root-demand traversal from its 21 clipped roots produces 2,081,591
active rows and 240,373,647 active atoms. It requests 457,098
repair rows / 2,199,738 repair atoms. The target and wanted files
are durably saved in `B7-OR13-demand.tar.zst`, SHA256
`135af4c6a4eed9ff26fe02031578c4d78ac48c41301d2e1fa54a825f50f9eba7`.
This is a frozen exact target list, *not* a completed wave or
an accepted new mask. We deliberately did not launch another
unchanged destructive candidate-narrowing pass before testing
the new moving-band proof choices. Restore the wave-12 candidate
and the demand checkpoint unchanged; use the moving-band rule
as a selective rescue or independently verified local cover
condition for current missing atoms. Do not restore already
eliminated old atoms without a fresh closure audit.

The B8 restricted-language candidate is unchanged from the previous
draft's incomplete wave 7. The numerical classical interval and
Lean interval registry both remain unchanged.

Further exactly partitioning the remaining S=32 quarter into four
S=64 shape boxes closes three of those four, and raises the common
fixed coverage across the original sixth leaf to about
1.7948797376e-6 of its 3.6903932141e-6 residual. The corner is still
not fully closed. Every subbox has its own exact independent check;
the common portion is the intersection of their certified unions.

### The deleted root atom is not a physical-entry obstruction

An independent exact reconstruction of the actual root
`11212 | 3 | 121112` (outward arms) shows the source states are
(5,4), the two actual reverse shapes are exactly 7/19 and 11/29,
and the physical width ratio is approximately 0.42531677329161677.
The exact ratio enclosure and rational shapes lie inside S=16
left shape indices [8,9], right [2,3], ratio slot indices
[-9474,-9473]. All six earlier failing abstract parameter boxes
exclude this actual physical entry (their ratio range is near
0.4229 and the shape bounds also differ). Both a direct exact
continuant matrix calculation and separate reciprocal folding
audit this containment, using greedy actual hull bounds.

In fact, restrict *only* the initial parameter box of the original
pre-identity local verifier to that box, keeping the same chart,
same frozen wave-10 donor mask and depth 8. Both the original
exploration and original independent geometry checker verify the
entire old root band [4,132], **all 128 atoms** with zero failures,
including the deleted atom 8. No new moving-overlap offer is used
in this control. The optional identity version agrees. This is
not an interval theorem: a uniform full-row closure requires
proofs for other actual reachable histories and all successor
requirements. But for this concrete failed root the *actual
entrance parameters* are not the reason for the deletion.
It motivates source-history/shape reachability refinement,
rather than declaring a fixed numerical chart failure a true
spectral gap or continuing to deepen every abstract shape box.

Reproduce using `actual-root-box.py`, `audit-actual-root-box.py`,
`trim-original-restricted.cpp` and
`independent-original-restricted.cpp`, the exact frozen mask hash
and the 128-atom target list in the archived receipt. The only
difference in the restricted original checkers is the explicit
initial parameter subbox, with all later local arithmetic
unchanged. This pilot cannot establish that future reachable
states remain inside that subbox.

## Scope, time and next run

The scheduled run began at 2027-01-01 05:58:37 UTC (14:58 JST
preparation; 15 JST slot). The last exact physical-entry control
was compiled and checked at approximately 07:16 UTC. About
78 minutes of elapsed research, including substantial parallel
H2 and rational-fiber work, source/receipt audits and checkpoint
transfer. Computation, transfer and elapsed time are not summed
as a single CPU-time claim; log-specific timings are preserved.
This checkpoint does not extend the established classical
interval, change its diagram or assert Lean verification.

For the next run the B7 bank and wave-13 demand are ready, the
actual-entry diagnostic and coupled moving-band rule give two new
ways to reduce overconservative uniform parameter requirements,
and #195 preserves the separate H2 contextual/overlap diagnostics.
B8 can reuse the *method* only after independent chart/geometry
checks. Do not start at wave-9 or repeat completed raw small
pilots. Do not interpret a failed finite parameter model as a
true classical spectral gap. The targeted near-4.1 finite-model
hole arithmetic is recorded separately in #205.
