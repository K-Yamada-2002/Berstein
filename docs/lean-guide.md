# Lean theorem and verification guide

Start here to find the main mathematical statements rather than the chronological research notebooks. This is an index of the formalization integrated in [PR #113](https://github.com/K-Yamada-2002/Berstein/pull/113), with replay status as of 25 December 2026.

## Main theorems

| Result | Lean declaration | Verification and reproduction |
| --- | --- | --- |
| Left spine: $[g,4.52074679392250]\subset L\cap M_3$ | [`Berstein.B19Sharp.linked_exact_of_checks`](../research/2026-11-27-lean-mixed39/ternary-annulus/spine-452/b19-replay/B19Release.lean#L11) | [Completed fixed-table replay](../research/2026-11-27-lean-mixed39/ternary-annulus/spine-452/b19-replay/README.md#completed-successor-replay) · [commands](../research/2026-11-27-lean-mixed39/ternary-annulus/spine-452/b19-replay/README.md#reproduce) |
| Right attachment and exact limit: $[g,\alpha]\subset L\cap M_3$ using the left spine | [`Berstein.RightAnnulus.fully_joined_right`](../research/2026-11-27-lean-mixed39/ternary-annulus/spine-452/alpha-pilot/exact-limit/RightFullyJoined.lean#L15) | [Completed replay; exact shared splice, all annuli and limit point](../research/2026-11-27-lean-mixed39/ternary-annulus/spine-452/alpha-pilot/exact-limit/README.md#reproduce) |
| Maximal gap $(\alpha,\beta)$ in both classical spectra | [`Berstein.GapExclusion.maximal_common_gap`](../research/2026-11-27-lean-mixed39/right-gap-kernel/GapRelease.lean#L8) | [Kernel-checked endpoints and exclusion](../research/2026-11-27-lean-mixed39/right-gap-kernel/README.md) |
| Hazel: $[4.311899782451,4.52]\subset L\cap M$ | [`Berstein.AdaptiveHazelTraceCheck.hazel_span_of_parsed_cached_partition`](../research/2026-11-27-lean-mixed39/adaptive-quarter-pilot/bud-factor/HazelAcceptanceSound.lean#L117); [mathematical span theorem](../research/2026-11-27-lean-mixed39/adaptive-quarter-pilot/bud-factor/HazelComplete.lean#L127) | [Completed 1,478,232-row fixed-table replay and exact partition](../research/2026-11-27-lean-mixed39/adaptive-quarter-pilot/bud-factor/hazel-replay-2026-12-24/README.md) |
| Ranked Hazel: $[4.3118997824499431300111733,4.312]\subset L\cap M$ | [`Berstein.HazelRankComplete.ranked_both_of_first_replays`](../research/2026-11-27-lean-mixed39/adaptive-quarter-pilot/bud-factor/HazelRankAcceptanceComplete.lean) | [Completed rank-13 first-band tree, exact ID partition, reach and guard replay](../research/2026-11-27-lean-mixed39/adaptive-quarter-pilot/bud-factor/rank-2026-12-25/README.md#complete-concrete-first-band-acceptance) |

Here $g\approx4.373473241262008879$, $\alpha\approx4.520794225892001378$ and $\beta\approx4.520794225970451307$; the linked definitions specify the exact values, not rounded decimal endpoints. $M_3$ is the Markov spectrum constructed using digits 1, 2 and 3, so its membership implies membership in $M$. The left spine and right attachment together verify the connected span through the exact endpoint $\alpha$; the right gap is a separate theorem. The true left endpoint of the connected component is unknown.

## How the proof is organized

- **Definitions:** [classical Lagrange spectrum](../research/2026-11-27-lean-mixed39/lean-r7/PerronClassical.lean#L66) and [equivalence of approximation definitions](../research/2026-11-27-lean-mixed39/lean-r7/PerronDefinitions.lean#L57).
- **Mathematical bridge:** [Perron-to-classical membership](../research/2026-11-27-lean-mixed39/lean-r7/PerronClassical.lean#L153), successor coverage, infinite continued-fraction realization and noncentral height bounds. The main declarations above assemble these obligations.
- **Checkers and certificates:** the [B19](../research/2026-11-27-lean-mixed39/ternary-annulus/spine-452/b19-replay/README.md), [right attachment](../research/2026-11-27-lean-mixed39/ternary-annulus/spine-452/alpha-pilot/exact-limit/README.md), and [Hazel](../research/2026-11-27-lean-mixed39/adaptive-quarter-pilot/bud-factor/hazel-replay-2026-12-24/README.md) replay guides specify the fixed inputs, exact command sequences and toolchain pins. They may require a separate pinned numerical checkout and a prepared Lean overlay.
- **Historical work:** [Lean research log](../research/2026-11-27-lean-mixed39/README.md) and [cumulative method changes](method-changes.md). For a smaller worked example of width-ratio geometry, see [Bud](../research/2026-11-27-lean-mixed39/adaptive-quarter-pilot/bud-factor/README.md).

## Reading the verification status

The interval soundness theorems prove in Lean that if the stated checks accept, then the resulting points belong to the spectra. For large tables, the complete acceptance evidence is obtained by executing the verified checkers on the pinned artifacts; this is not a kernel reduction of every input row. The right-gap theorem has no external table-acceptance premise.

The completed connected span now reaches from **4.3118997824499431300111733 to $\alpha$**. The ordinary Hazel replay accepts all 1,478,232 fixed rows, 810 entrances and 33,210 noncentral guards. The older rank-13 extension additionally accepts all 1,398,344 first-band records, 71,423,449 atoms, all move/reach conditions and 69 radius-34 guards. It is not a verification of the later, much larger #127 candidate. See the [rank replay record](../research/2026-11-27-lean-mixed39/adaptive-quarter-pilot/bud-factor/rank-2026-12-25/README.md).

For citations, pin the relevant theorem and replay record to a commit. This index does not change numerical results, proof sources, certificates, or replay paths.

### Branch-19 / four-word extension (26 December, draft)

The [Branch-19 progress index](../research/2026-11-27-lean-mixed39/adaptive-quarter-pilot/bud-factor/branch19-2026-12-26/README.md)
separates the newer #127/#138 numerical certificate from the completed
rank-13 Lean range. The main conditional analytic theorem is
`HazelPath35.both_of_path` in its `source/HazelPath35.lean`.
It requires a genuine corrected physical path avoiding the seventeen
literal outward bans, and the actual radius-35 guard receipt. The
active-run/rank, marked flag, long-move and recursive protection
theorems are indexed in that directory. All 19 input partitions,
necessary flags, first trees of ranks 9–19 and the stated actual
local protection/exterior-cut receipts have been checked. The full
inverse-parent cover and first-band trees of ranks 1–8 are not yet
complete in Lean. The numerical endpoint and Lean-verified interval
on this branch remain unchanged.

### Branch-19 continuation and direct safe covers (27 December, draft)

The [next progress index](../research/2026-11-27-lean-mixed39/adaptive-quarter-pilot/bud-factor/branch19-2026-12-27/README.md)
adds the full rank-8 replay and the earlier local-arrival phases 4–5,
plus a sufficient direct safe-donor tree checker. Actual physical
streams, fired-duty exclusion and ranked pair chains are connected in
kernel theorems; global corrected path existence is still outstanding.
The verified interval is unchanged.

The flag-only lemma `HazelFlagOnly19.direct_of_checked_and_flags`
combines original accepted geometry with a separate safe-donor check on
the *same* tree. The hybrid checker has the explicit whole-atom bank
protection premise. The 27 December record names the exact input
partition and acceptance evidence, separately from path closure.

### Branch-19 local-policy closure (28 December, draft)

The [28 December source and replay index](../research/2026-11-27-lean-mixed39/adaptive-quarter-pilot/bud-factor/branch19-2026-12-28/README.md)
now gives the conditional main theorem
[HazelBranchEndToEnd19.both_from_verified_local_coverage](../research/2026-11-27-lean-mixed39/adaptive-quarter-pilot/bud-factor/branch19-2026-12-28/source/HazelBranchEndToEnd19.lean).
A total accepted local policy constructs the actual infinite
ranked path and jointly transports every fired duty; exact local
cut necessity connects it to the existing height guard and classical
spectra. All 403,643 rank-7 rows have full geometry and disjoint
strict/hybrid local-cover acceptance; ranks 10–19 have 87,796 of
87,815 selected covers accepted. The remaining lower/ordinary rows,
19 high cells, complete cut necessity and input bindings are not
yet discharged. The Lean interval lower reach is unchanged.

### Branch-19 finite certificate implication (29 December, draft)

The [29 December proof and build index](../research/2026-11-27-lean-mixed39/adaptive-quarter-pilot/bud-factor/branch19-2026-12-29/README.md)
now links to the main kernel-checked theorem
[HazelBranchCertificate19.checked_interval_subset](../research/2026-11-27-lean-mixed39/adaptive-quarter-pilot/bud-factor/branch19-2026-12-29/source/HazelBranchCertificate19.lean):
a single pure finite certificate check returning true implies
[4.31180159050316831821970, 4.312] ⊆ M ∩ L.
The [cached grouped checker theorem](../research/2026-11-27-lean-mixed39/adaptive-quarter-pilot/bud-factor/branch19-2026-12-29/source/HazelGroupedCertificate19.lean)
proves the same implication with verified grouped residual census and
cached interval projections. The exact selected first-cut duties and
fixed root entry no longer require abstract infinite-path premises.
All 142 transitive custom modules were independently rebuilt from
pinned sources and the documented import-only adapters; the new
theorem's only axioms are propext, Classical.choice and Quot.sound.

The full actual-data check and parser/receipt binding remain to be
completed, including lower/ordinary rows and the remaining high-rank
cells. This is a checker-soundness advance, not new acceptance of a
full certificate or a change to the Lean-verified endpoint.

### Partitioned certificate and ordinary-row replay (30 December, draft)

[Partitioned soundness and replay guide](../research/2026-11-27-lean-mixed39/adaptive-quarter-pilot/bud-factor/branch19-2026-12-30/README.md)
adds the kernel theorem
`HazelPartitionedCertificate19.partitioned_interval_subset`:
exact disjoint normal ranked and ordinary ID partitions can be
accepted separately on the same finite certificate, and the grouped
census check no longer evaluates the direct reference census.
Unmonitored ordinary rows can transport previously checked base
geometry to rank nineteen; new ordinary repair replays use the
proved independence from the ranked masks. The first 25,000
ordinary nonempty rows have exact complete native local-cover
acceptance. The full Branch-19 interval and remaining rows are
still not accepted, so the verified lower reach is unchanged.

The 30 December draft also adds
[streamed witness soundness](../research/2026-11-27-lean-mixed39/adaptive-quarter-pilot/bud-factor/branch19-2026-12-30/source/HazelStreamingWitness19.lean),
which accepts independently checked disjoint tree batches without
a single in-memory tree lookup, and a sparse residual census with a
proved dense-array/sparse-lookup binding. The exact residual
complement was already accepted; the new exact prepared flag census also passed all 2,134,049
records in a full Lean interpreter replay. The full Branch-19 interval is not yet accepted.

### Branch-19 monotone protection-bank refinement (31 December, draft)

[New proof and receipt index](../research/2026-11-27-lean-mixed39/adaptive-quarter-pilot/bud-factor/branch19-2026-12-31/README.md):
`HazelBankMonotone19.long_hybrid_tree_bank_mono` transports an accepted
normal tree to a bank preserving all its old memberships. New bank
roots still require jointly accepted recursive certificates. Seven new
whole-atom roots were accepted by the pinned Lean protection checker;
five remaining high-rank original traces now pass the expanded-bank
flag-only check. No new whole interval acceptance is claimed.

The branch-19 draft now also includes
[versioned normal witness soundness](../research/2026-11-27-lean-mixed39/adaptive-quarter-pilot/bud-factor/branch19-2026-12-31/source/HazelVersionedWitness19.lean)
and [recursive batch and on-demand discharge soundness](../research/2026-11-27-lean-mixed39/adaptive-quarter-pilot/bud-factor/branch19-2026-12-31/source/HazelAutoDischargeAssembly19.lean).
The latter explicitly models the direct rank-discharge alternative of
the native recursive replayer, instead of requiring it to enumerate
all such jobs as finite tree headers. Rank 6 geometry is fully accepted
(616,495 rows); the safety receipts cover 616,493, with two unresolved.
The full new interval is still not accepted.

The exact native receipt binding and bank-root join are also in the
31 December draft. The Lean join accepted all 4,495 exact joint roots
against the previously accepted recursive job headers; the independent
rank comparison found zero mismatches. The checked write-once grid
proof relates the two rank input interpretations rather than assuming
an unrelated grid. See the same proof/replay index for details.

The 31 December draft proves a sharper reachable-state invariant:
an unconditional zero-deletion flag can never be selected as a
destination (valid duties cannot be empty). The live-target checker
therefore need not cover such source atoms. Old full normal
receipts remain valid by disjunction; the full residual and physical
height proof is unchanged. Rank 6 is now locally complete (616,494
full plus one live-target row). The complete new interval still
requires the other rank and global data checks.

### Branch-19 continuation: moving overlap and refined endpoint geometry (1 January, draft)

The [1 January progress index](../research/2026-11-27-lean-mixed39/adaptive-quarter-pilot/bud-factor/branch19-2027-01-01/README.md)
links kernel-checked `pair_check_sound` and `mixed_normal_coverage_from_trees`.
The new checker verifies overlap at the same physical width ratio,
rather than insisting that separate fixed inward projections overlap.
It accepts a previously unresolved local box in ordinary row 1095431;
the full row is not yet accepted. The verified spectral endpoint is unchanged.

The same 1 January draft also verifies that actual finite continued-fraction
histories extend the two initial entrance words. The new rooted-ready
selector permits an exact unreachable-box check. At one of the last
ordinary row's difficult boxes, an independent outer census found a real
hole in the **abstract** local donor model, but the shape parameter is
impossible for any finite ternary continued fraction. The rooted local
Lean check accepts that box by exclusion; this is not a spectral gap.
All 766,884 rank-5 geometry rows have passed; 766,883 have selected safe
witnesses, with only row 1118416 remaining. See the 1 January index.

The 1 January continuation proves the full conditional interval theorem
using the rooted and then state-aware history invariant. The main
interface for subsequent **local** checker formats is now
`HazelNormalPolicy19.RowPolicy`: old, moving-pair, rooted, stateful and
trimmed certificates all imply one policy, which
`branch_both_interval_of_policy_certificates` composes with the
existing full path and height checks. See the linked progress index.
The first 100,000 rank-4 rows passed both local geometry and selected
safety. The full conditional theorem is not yet instantiated.

Further 1 January: all **766,884 rank-5 rows** now passed geometry and
selected safety (one live target); a new joint protection root allowed
the final full-target row. Rank-4 prefix 130,000 likewise passed.
The last ordinary leaf has explicit Lean-checked finite state/shape
witnesses from both root seeds for each arm independently; further
single-arm exclusion alone cannot eliminate that leaf as a whole.
Final 1 January rank-4 prefix: 150,000 rows fully verified for
geometry and selected safety, with no unresolved IDs in that prefix.

2 January: the [R13 auxiliary-graph route](../research/2026-11-27-lean-mixed39/adaptive-quarter-pilot/bud-factor/branch19-2027-01-02/README.md)
has now been started on the Lean draft. The exact 56-state graph map,
local donor and cover-tree soundness, sparse-mask monotonicity, and
conditioned ratio enclosure are kernel checked. All eight actual
R13 root rows (including the ternary bridge), 1,493 atoms in total,
passed complete local closure. The whole table and guards remain
unverified, so the globally accepted Lean interval is unchanged.

The ordinary R13 checker now also has a proved cache equivalence.
Its first 1,000-row replay closed 904 rows (170,401 atoms); the
remaining 96 require the conditioned projection format. The
conditional ordinary-family-to-infinite-path theorem and a
52-context two-digit-padding lemma are kernel checked.

Later 2 January: the 96 missing rows closed by ordinary shape
refinement, and all rows 1,000--2,999 passed. The first 3,000 R13
rows (566,023 atoms) are locally closed. The conditioned donor
and mixed tree soundness are also proved; the 96 original
conditioned rows pass in their original mesh-16 form, independently
of the refined ordinary proofs.

Branch-19 rank-4 checked prefix reached 205,000 fully accepted
local selected-safe rows. The previous global Lean interval is still the same.

The new cached native R13 verifier has accepted the exact first
20,000 rows (3,753,467 atoms) including a fully ordinary mesh-64
prefix. Sparse monotonicity and the infinite-path implication
for mixed/conditioned certificates are proved as well.

Final 2 January: R13 first 50,000 exact rows (9,325,798 atoms)
locally verified, plus all eight root rows. The full-mask native
persistent replayer ran the 20,000--49,999 ranges; one exceptional
row 33342 was independently closed by the mixed checker. The
rank-4 old proof's prefix reached 250,000 fully selected-safe rows.
No global Lean endpoint changed.
