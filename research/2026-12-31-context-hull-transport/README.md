# B7/B8 restriction and true-hull transport: root-directed exact search

31 December 2026 JST. **Exploratory checkpoint, not a new spectral interval
or a closed covering certificate.** All statements about roots from the
candidate masks below are conditional on a separately replayed global closed
cover. The interval registry is unchanged.

The [B7 short-background theorem](../2026-12-31-short-context-extensions/README.md)
and [B8 synchronization theorem](../2026-12-31-context-synchronization/README.md)
provide two rather small literal languages below the present left frontier.
Every old R13 ban contains a B7 ban; hence adding `1213112,2113121` to
R13 gives exactly B7. For the intersection of R13 with B8, add only
`12131122,12131123,22113121,32113121`. These restrictions are distinct
from the previously tried [directed R13 restrictions](../2026-12-29-r13-context-restriction/README.md).

| Language | Actual ordinary states | Total chart states | Independently bounded raw cap |
| --- | ---: | ---: | ---: |
| B7 | 44 | 55 | <4.301922980814793 |
| R13∩B8 | 52 | 64 | <4.307062127506085 |

A fresh literal suffix-automaton product checks every reachable digit
transition; the old R13 auxiliary hull and shape map are separately
checked for every legal positive edge and partial restriction. The
new actual extreme tails are obtained by alternating greedy digits
and independently checked via exact periodic-prefix rational enclosures.
The independent literal products have 44 and 60 reachable state pairs
respectively. No unverified digit transition is admitted.

## Exact conservative transport of an old mask to new true hulls

The previous R13 study proposed but did not implement coordinate
transport. Rather than keep the original (and now partly inaccessible)
auxiliary convex hulls or blindly reuse identical normalized row indices,
compute exact outward brackets of the **actual restricted extrema** with
the old invariant past shape intervals. For a fixed past ratio r, let
P(r,x)=(x−m)/(M−m)·(1+rM)/(1+rx) be the old normalized coordinate.
The new true interval maps to [a,b] in that coordinate, with offset o=a
and width factor k=b−a. Where the old/new exact greedy streams agree,
pin the corresponding endpoint to 0 or 1 exactly. Otherwise monotonicity
of the normalized map and directed rational endpoint brackets enclose a,b
for the whole past interval. For k, use the coupled positive quadratic
Bernstein coefficients of

    (new_M−new_m)/(M−m) · (1+rm)(1+rM)/((1+r new_m)(1+r new_M)).

The ratio of positive Bernstein polynomials lies between the minimum and
maximum of their coefficient ratios. This avoids the large artificial
width uncertainty from treating the two endpoint contributions separately.

At a new ratio rho_new, the original auxiliary ratio and normalized
height are

    rho_old = rho_new·k_L/k_R
    z_old = (o_L+rho_old·o_R+(k_L+rho_old·k_R)z_new)/(1+rho_old).

For a negative relative orientation reflect the right-arm interval;
when rho_old>1, read the reciprocal old bin with exchanged states and
reflect the old height band if the relative orientation is negative.
For every feasible old ratio bin, pull its available old height runs
back by the exact integer affine inequalities at both bounding ratio
endpoints, using outward shape enclosures. Intersect the resulting
unions across all possible bins, retaining only whole new height atoms.
The original old R13 mask is the seed, not a certificate for the
restricted language. No inference of spectral inclusion is made from
its transport; each future local proof uses the actual new graph.

B7 transports 454,550,033 auxiliary atoms into 429,569,725 true-hull
atoms (2,534,950 rows); 754,200 rows have both axes exactly unchanged.
The independent `Fraction` pullback audit sampled 10,136 rows, including
all maximal-ratio rows and 4,096 deterministic random rows. It checks
1,269,752 retained atoms and exact swapped-ratio handling in the full
old-bin intersection. After transport, the same local exact checker and
same modulo-64 row sampling give:

| Seed | Checked rows | Checked atoms | Bad atoms |
| --- | ---: | ---: | ---: |
| B7 auxiliary | 39,609 | 7,101,883 | 78,878 |
| B7 transported true hull | 37,638 | 6,710,415 | 26,980 |

This is a matched checker/row-index pilot with changed physical coordinates,
not identical tested physical configurations. The true-hull seed has a
smaller local deletion rate (~0.40% vs ~1.11%). It is a useful comparison,
not evidence that no final holes remain. For R13∩B8 the analogous transport
retains 592,469,962 of 613,374,272 auxiliary atoms in 3,432,448 rows, and a
modulo-128 exact pilot tests 26,090 rows / 4,628,529 atoms with 14,514 bad
atoms (~0.31%). The independent B8 pullback audit also checks 12,273 rows and 1,443,962 retained atoms, including 4,471 swapped-ratio bins.

### Exact physical entrance guards, conditional only

The initial B7 true-hull seed has 20 guarded root bands, and after the fifth
complete demand wave a replacement for one truncated band still covers the
same conditional interval. A separate exact checker recomputes every stem
shape, width ratio, guaranteed normalized target interval, all fixed
noncentral sites and the beyond-prefix perturbation bound. The exact
rational union is connected and overlaps the current proven component.
Its inward endpoints are

    [4.301922980815770948, 4.311817639275288707].

For R13∩B8 there are 14 exact guarded conditional root bands with an
analogous union from approximately 4.307062127506488 to 4.311817594544344.
These are **conditional target bands only**; not one additional real
spectral interval is claimed. An independently audited stationary
cover is still required. The distance between the B7 conditional left
endpoint and background cap is about 10^-12, demonstrating that entry
geometry and noncentral guards are not the present main difficulty.

## Root-demand pruning without a prior full dependency cache

Demand selected root atoms, capture exact local sufficient covers, and
recursively demand their donor spans. Old rows without any captured
proof record remain unproved: the merger retains whatever captured
old spans exist, but does not require (or infer) coverage for untouched
old atoms. The next root-demand traversal must request missing parent
spans explicitly. A record is never accepted as final merely because
it was present in a previous cache.

For large dependency files, `merge-stream.cpp` and `root-repair-stream.cpp`
index row file offsets, read only the requested row's spans, and avoid
loading the entire capture graph in memory. Independent matched wave-4
controls give byte-identical 158 MB merged dependency records and
byte-identical wanted/repair outputs compared to the previous mmap/
whole-job implementations. These are computation accelerators, not
changes to the exact local verifier. The later batched root traversal
sorts each frontier by its cache file and offset, changing evaluation
order but not the monotone dependency rule. It reproduces the same
wanted and repair masks byte-for-byte on the wave-four control. The
wave-seven traversal was restarted with this accelerator rather than
waiting on scattered random I/O. The streamed merger also checks
complete target receipts and rejects duplicate row records.

A single broad B7 root and a root near the background cap, independently
traversed against the same complete wave-5 cache, give exactly the same
1,493,497 repair rows and 110,492,528 repair atoms (only 16 rows and 1,268
atoms fewer than using the full 20-root chain). Merely reducing the
number of root entrances therefore does not meaningfully reduce this
particular recurrence difficulty.

## Progress at the complete-wave boundary

See `progress.json`, the captured logs and checksums for the latest
complete wave and any **partial** next wave. No incomplete row is counted
as a passed row or used for a claimed deletion. Partial passes are resumed
against the same frozen predecessor mask using the explicit unfinished
row/atom list; all completed disjoint fragments must partition the
original target list before merging and starting a new wave.

## Reproduction and checkpoint

Restore the previously verified R13 auxiliary chart and checked old
round-34 mask, using `research/2026-12-28-r13-closed/mask-parts/`.
The old uncompressed mask SHA256 is
`3a2dcb1528e362fafa0f4057c33f26e8331d7a9bbaa1a7d35e214bb5d0e0fb15`.
The supplied source archive includes original checker copies, the
new restricted-chart and transport code, conditional physical-root
checker, and the exact demand/streaming controls. Extract and verify
`archive-members.sha256` in a scratch directory. It is possible to
regenerate the seed and the complete waves from these inputs.

The wave-5 private resume checkpoint is named
`B7-wave5-complete.tar.zst.part-00` and `part-01` (concatenate in order).
Its combined SHA-256 is
`1168511ffd662837128e8f74328dfb245e2435b0057ac572f5a260af61dce317`.
The archive itself includes a member manifest, the frozen candidate,
all complete merged dependencies through wave 5 and the exact guarded
root-chain recheck. Wave 6 is also complete and independently root-rechecked;
its incremental private checkpoint is `B7-wave6-incremental.tar.zst.part-00`
through `part-04`, combined SHA-256
`93afd6c440a3a3c84ad0b61b9ac0e468a94bf9a4178be48022d8503faa4b442a`.
Restore wave 5 first and then wave 6 over the same scratch root. The two
archives include all complete merged dependencies and the frozen wave-6
candidate; the latter retains the same conditional 20-root chain.
They are not proof certificates. Later checkpoint receipts, if any, are
recorded in `progress.json`. Large dependency
caches are not public Git objects; their hashes and reproduction tools
are. A stationary demanded subset, if found, must be replayed
independently in exact arithmetic using the final `wanted` mask and
all root guards checked again against that exact mask before it can
upgrade the interval ledger. No Lean claim follows automatically.

To regenerate the true-hull seeds after extracting the source archive to
scratch, let `repo` be a symlink to the pinned repository, and run:

```sh
mkdir -p stable
cat repo/research/2026-12-28-r13-closed/mask-parts/rows.round34.zst.part-* > stable/rows.round34.zst
zstd -dc stable/rows.round34.zst >stable/rows.round34
sha256sum stable/rows.round34
python3 literal_context_chart.py b7 lift 1213112 2113121
python3 literal_context_chart.py b8 lift 12131122 12131123 22113121 32113121
for x in b7 b8; do
  python3 true-hull-chart.py "$x" "${x}_true"
  python3 transport_input.py "$x" "${x}_true" repo/research/2026-12-28-r13-closed/data/aligned/old.chart >"${x}_true/transport-input.txt"
  g++ -O3 -std=c++17 transport.cpp -o transport
  ./transport "${x}_true/transport-input.txt" "$x/rows.round0" "${x}_true/rows.transport"
  python3 audit_context_chart.py "$x" "${x}_true" repo/research/2026-12-28-r13-closed/language.json
  python3 audit_transport.py "${x}_true/transport-input.txt" "$x/rows.round0" "${x}_true/rows.transport"
done
# Exact checker copies and low-memory demand tooling:
g++ -O3 -std=c++20 -fopenmp lowerA/trim-tiered.cpp -o trim
g++ -O3 -std=c++20 -fopenmp stable/independent-range.cpp -o independent
g++ -O3 -std=c++20 root-repair.cpp -o root-repair
g++ -O3 -std=c++20 root-repair-stream.cpp -o root-repair-stream
g++ -O3 -std=c++20 root-repair-batch.cpp -o root-repair-batch
g++ -O3 -std=c++20 apply-trim-fast.cpp -o apply-trim-fast
g++ -O3 -std=c++20 merge-partial.cpp -o merge-partial
g++ -O3 -std=c++20 merge-stream.cpp -o merge-stream
# Root lists and wave-0 root guard receipts are supplied.
# Demand scripts expect roots.json/roots.targets copied from the frozen
# chain or the checkpoint; they can regenerate roots after deletions.
```

### A depth/order rescue control

A deterministic 256-row sample of 372 **previously deleted** B7 wave-six
atoms was replayed against the same frozen wave-five donor mask, removing
the tiered-donor preference and then allowing more total extension digits.
At depth 8, 24 atoms already become provable under the changed search
order. At depth 10, 48 atoms are accepted; at depth 12, 49. A separate
exact target-only verifier, with the same full frozen donor mask, accepts
all 24 / 48 / 49 respective atoms with zero failures. This distinguishes
witness-selection effects from the strict depth cap, and does not imply
that the remaining atoms cannot be covered by other methods. A combined
primary depth-8 pass and a rescue-only depth-10 pass over its 348 failed
atoms accepts 24 extra; `combine_rescue.cpp` clips each exact dependency
record to the accepted parent atoms of its own pass and verifies the
partition. The union's 48 accepted atoms all pass the independent exact
replay. The rescue receipt partitions the 348 primary failures into 24
rescued and 324 remaining, with 2,605 captured spans. This gives a reproducible selective deeper fallback for future
waves, not a closed cover or a change to the actual interval.

A conservative repeated pruning of **only the already captured B7 wave-six
proofs** has empty fixed point after seven sweeps; the analogous R13∩B8 complete wave-six recorded-capture kernel empties after six sweeps. This excludes those
specific recorded alternatives only; it cannot exclude a cover using other
legitimate choices or deeper moves. The current further demand search
is specifically trying to replace such invalidated dependencies.

R13∩B8 also has a complete wave-6 private checkpoint
`B8-wave6-complete.tar.zst.part-00` through `part-02`, combined SHA256
`428f8cf451ae51f4f5fd3345071ca0dd250a285254ed5b4dd125cf0fed50c2b8`.
This independently recorded archive includes the full complete B8 candidate
and merged dependency records, guarded conditional chain and hashes. It is
separate from the B7 checkpoint and is not a theorem.
