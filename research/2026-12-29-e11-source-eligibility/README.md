# Source-specific obligations in the E11 width-chart repair (Dec 29)

**Scoped experiment only. No new interval in L or M is claimed.**
Base checkout: `7cc4d21d98fc67d9bc76c3eaec28ca7e70615a50` of Berstein, specifically
`research/2026-12-28-run` and the independently replayed Hazel 19-rank table.
The main proof has other complete interval extensions; this experiment is about
the persistent E11 closure bottleneck, not a claim about their endpoints.

## 1. A genuinely absent local sum under the old joint duties

In the original 11-rule experiment, the hot child rows
`(513296,158)`, `(513297,160)` share a reverse parent
(row 1337892, rank 20, `211312/31`, swapped ordering). The local proof
on chart states 14,24 (sign 1) asks simultaneously to avoid `1122`
and `1123` on the second arm. At 25 distinct failed leaf boxes, 124
piece midpoints were tested by `leaf_gap.py` against a *relaxed* sum
allowing all Hazel graph transitions apart from these literal prefix
duties. Twenty-four points were excluded by complete adaptive finite
cylinder enumeration, without any rank or new-alarm restriction.

The independent `leaf_certificate.py` does not use this adaptive
enumeration. At leaf 20, it enumerates each arm separately to a fixed
depth (5 or 10), evaluates endpoints by exact reciprocal fractions,
normalizes them at the exact rational midpoint shape and width ratio,
and uses ordered interval sums to exhaust all pairs. The following
are positive-width gaps in this relaxed normalized local sum, containing
two actual failed proof-piece midpoints:

| proof piece | depth each arm | left/right cylinders | outer gap width (approx.) | midpoint clearance |
|---|---:|---:|---:|---:|
| 0 |10|32,735 / 35,467|7.42808521748669e-7|1.37131580110789e-7|
| 6 |5|154 / 166|8.13438437534922e-5|2.72372769073289e-5|

The exact rational endpoints and parameters are in
`receipts/leaf-certificate.json`. The normalized coordinates are
not classical heights. The parameters are rational points of a
chart box, not asserted to be actual compatible infinite pasts.
The missing points show that refinement alone cannot prove those
fixed-parameter local duties as stated. They do **not** prove a
gap in L/M or rule out a different old parent/cover.

The exact outer endpoint check uses
`(x-m)(1+rM)/((M-m)(1+rx))`, increasing in x and decreasing in m,M
on the true endpoint domain. The recorded chart hulls bound each
m,M; hence using (xlo,mhi,Mhi) and (xhi,mlo,Mlo), clipped to [0,1],
is safe. The second arm is reflected for sign 1.

## 2. A weaker rule family with a lower noncentral height bound

`receipts/long-plan.json` gives the 11-rule header (two redundant
initial rules have their marks suppressed; they are absent from the
actual guard). Compared to the original E11 plan, use the longer
core `1131211231` from origin 11, and terminal condition `21` in
rules 9 and 10. This leaves 17 origin-word pairs. The independent
literal-progress rooted graph has 149 states, 372 edges; every
rooted state has a path of length <=2 to an all-2 continuation.
Exact Q=2^256 outward reciprocal iteration for 192 steps yields
noncentral height upper bound

    4.311517600917479542

rounded outward. This is a guard, not a covered target interval.
It is weaker than the original E11 guard 4.31135005545..., but
improves on the previously targeted 4.31157660 threshold.
The plan has 2,096,461 flags vs 2,512,758 in original E11.
The new longer monitored core has 130,715 flags vs 488,429 for
the previous last rule. Independent backward projection audit:
3,299,265 tests, all 2,089,016 required marks are retained
(`receipts/long-opposite.json`).

## 3. Source shape conditioning

A shared partial-menu chart state can correspond to several
ordinary origins. The original `label` conservatively sets all
flags compatible with any such origin. But if an activating digit
is the *first* digit of the hand, the ordinary origin must have
shape in an interval meeting the current source shape parameter box.
A concrete example is shared partial state 38, representing origin
states 8,11,13,22,27,30,31. The exact shape ranges of origins 8/27
and 11 are disjoint.

`source_duty.cpp` first tests this condition when collecting local
landing duties. This alone did not close the final hard long-plan cell.
`source_offers.cpp` propagates the same condition into every new donor
query and clipped-alarm subtraction. The source shape interval is
outward, including endpoints; a duty is discarded only on strict
disjointness from **every** listed compatible origin. A matching
activation later in a hand occurs in an ordinary state, so the usual
literal label suffices. The tail signature for an activation at
offset zero is uniquely identified by the rule and core prefix of
length hand_length-1; longer labels are not changed. Thus on a fixed
parameter box the remaining flags are a conservative superset of
the true flags. The cache key includes the filtered tail signatures
and the actual allowed rank. History tags can likewise be narrowed
when their certified past shape range is disjoint (none cleared on
the two-cell pilot).

A second optional improvement (`SHAPE_BUDGET`) constructs all possible
weak-duty suffixes with each ordinary-origin past shape range, by
outward reciprocal propagation through the already read trigger/core
prefix. The old unconditioned budget is exactly the minimum over all
these terms (asserted in code), and shape-dependent budget drops only
terms strictly disjoint from the parameter box. On the two-cell pilot
only 1,394 of 7,164,914 donor-arm checks relaxed this budget, and the
budget alone did not fix the remaining cell.

The matched two-cell long-plan pilot:
* baseline `diag.cpp`: one cell unresolved;
* local source-duty filter `source_duty.cpp`: one unresolved;
* source-dependent weak budget only in addition: one unresolved;
* source-aware donor offers + source-duty + weak budget: **zero
  unresolved**, 12/12 local proof successes, 137,218 incompatible
  activation bits cleared in donor queries.
See the corresponding `hot-*.json` receipts.

This proof is restricted to the selected two target atoms. Full marks,
history cuts, old table and rank metadata were loaded for *all* donor
checks, but reverse proof obligations were visited only for the specified
target cells. A complete global replay, including all remaining history
cuts and the entry, is necessary before any new interval claim.
All clipped alarm computations are outward; the hybrid mode leaves
unconditional whole-cell exclusions in force. The experiments retain
the original seven-history and partial-cut constraints.

## 4. Reverse-check grouping (optional performance experiment)

Initial no-local-proof reverse tests of adjacent atoms with equal
rank and identical origin/trigger/core-prefix activation label are
monotone: replacing a whole union implies replacing its constituents.
`group.cpp` groups exactly these tests, trying the union first then
bisecting on conservative failure. It uses the same full old rank/flag
table; it is enabled only for the unconditioned initial phase.
For the long plan, 2,096,461 flags reduce to 1,487,170 canonical
atom labels and 1,278,687 contiguous equal-rank blocks (max length 15).
Matched sample: 21,308 flags, 13,460 groups, 13,462 attempts, same 52
deferred flags and identical 1,045 pending cells (word-for-word).
The full run was stopped for time after ~29k flags; this is not a
complete replay. The modest matched time saving does not justify
claiming a major speedup.

## 5. Reproduction

Use a separate checkout of the pinned commit and the validated Hazel
rank cache; do not overwrite the user's working tree. The cache has
these SHA256 values:

    chart  8ebf9c3df98756f5f58741be21344aa61a2c9217ef153b046f2f0f9d34a775fd
    rows   97828b0f11b1209d6d0a7ffa5136442d3b136cfb56a0014da17242367651b3f0
    bres   3f81a05b2bf7be8916d799b8fe843f592fa6e390abbf4ddd9cee9388e85a9935
    lowres 7f633d103575bce716f580c66daa387e47aba6cc73cea824787d24f62d13c858

From this experiment directory:

    REPO=/path/to/pinned/Berstein
    CACHE=/path/to/rank/state
    python3 -BS guard.py "$CACHE/chart" receipts/long-plan.json --skip 0,1
    python3 -BS long_plan.py "$REPO" "$CACHE" long-alarms
    python3 -BS long_opposite.py "$REPO" "$CACHE" long-alarms
    python3 -BS leaf_gap.py receipts/hot-diag.log "$CACHE/chart" leaf-gap.json
    python3 -BS leaf_certificate.py "$CACHE/chart" leaf-gap.json leaf-certificate.json

The literal guard and both independent local gap algorithms do not
depend on compilation or successful global closure. All C++ sources
here are frozen full single-file snapshots of the experimental
verifier generated from the pinned owner's build script, not a
production patch. To reproduce old hot diagnostic, use owner marks:

    python3 -BS "$REPO/research/2026-12-28-run/marks.py" "$CACHE" original-alarms
    g++ -O3 -std=c++17 diag.cpp -o diag
    TARGET=hottest QUICK=1 ONLY64=1 DUMP_LEAF=1 ./diag \
      "$CACHE/chart" "$CACHE/rows" "$CACHE/bres" "$CACHE/lowres" \
      p0 p1 p2 p3 p4 p5 p6 "$REPO/research/2026-12-28-run/holes.txt" \
      < original-alarms > old-hot.json 2>old-hot.log

This old diagnostic exits nonzero (two unresolved atoms).
For the long-plan matched baseline / source-aware improved replay:

    env TARGET=hottest ONLY64=1 SPLIT_SOURCE=1 ADAPT_SHAPE=1 \
      CLIP_ALARMS=1 CLIP_LOCAL=1 DUMP_LEAF=1 ./diag \
      "$CACHE/chart" "$CACHE/rows" "$CACHE/bres" "$CACHE/lowres" \
      p0 p1 p2 p3 p4 p5 p6 "$REPO/research/2026-12-28-run/holes.txt" \
      < long-alarms > baseline.json 2>baseline.log

    g++ -O3 -std=c++17 source_offers.cpp -o source_offers
    env TARGET=hottest ONLY64=1 SOURCE_DUTY=1 SOURCE_OFFERS=1 \
      SPLIT_SOURCE=1 ADAPT_SHAPE=1 SHAPE_BUDGET=1 \
      CLIP_ALARMS=1 CLIP_LOCAL=1 ./source_offers \
      "$CACHE/chart" "$CACHE/rows" "$CACHE/bres" "$CACHE/lowres" \
      p0 p1 p2 p3 p4 p5 p6 "$REPO/research/2026-12-28-run/holes.txt" \
      < long-alarms > improved.json 2>improved.log

No floating point value is used to authorize a cover, guard bound or
excluded midpoint; decimals in this note are for readability only.

## 6. Further scoped checks

The 60-cell hard-target long-plan replay (full flag set loaded) now
leaves **zero** unresolved: 1 already accepted at the initial phase, 56 at S32, remaining 3 at
S64. The prior matched check left one unresolved. The improved replay
cleared 3,981,384 impossible activation signatures and 87,701
impossible residual-history hits across donor queries. Original E11
with the same source-aware changes still failed one of the two
hardest targets; no claim is made there. See `receipts/hard-offers.json`
and `receipts/hot-offers-original.json`.

The exact source-subfamily classification is also reproducible:
`python3 -BS subset_audit.py "$REPO" "$CACHE/chart"`.
It considers the 1,024 masks of ten optional origin-word pairs in the
original E11 rules, removing the first redundant rule throughout.
Outward extrema at Q=2^128, 64 rounds, with a matching lower bound
obtained by extending the extremizing finite paths, show that exactly
16 masks have noncentral cap below 4.31157660. The unique minimum
(mask 190) has 16 origin-word pairs and cap <=4.311543659482318310.
The least rejected cap is >4.311576607154479, separated from the
threshold by >7.15e-9. The classification is only within the fixed
optional-origin family, not across general forbidden words. Lower
bounds use the uniform diameter bound on length-n CF cylinders
and the nonexpansiveness of reciprocal maps to account for all
outward rounding. All rooted states admit a path of length <=2 to
an all-2 continuation; backward states are reachable from one
of the two rooted stems.

`source_full.cpp` adds a full-row / disjoint shard interface:
set ALL_ROWS=1 and IDMIN, IDMAX to a contiguous half-open row ID range,
instead of TARGET. Every shard still loads all donor metadata; the
reported number of local history cuts and visited flags must sum
to the complete plan when assembling disjoint shards. A complete
run has not yet been performed. This is an interface for follow-up
work. Source eligibility's finite-state argument is in
`source-lemma.md`.

### Expanded matched sample and implementation audit

The optimized `source_fast.cpp` precomputes for each incoming path
the set of activation bits that could start at offset zero and their
ordinary-origin shape hulls. It performs identical eligibility tests
without repeated string or signature-map lookup. The two-cell
long-plan check produces identical semantic counters with or without
the optional shape-rank budget. A separate GCC UBSan build of
`source_full.cpp` also produced the same accepted cells and counters,
with no undefined behavior report.

The broader frozen set `broad-target` has 180 rows/cells: the original
60 hard targets plus 120 pseudo-random (seed 20261229) distinct
pending cells from the 13,201-cell long-plan initial screening
(`receipts/wide-plain.txt`). All 180 close with fast source eligibility
and **without** SHAPE_BUDGET: one at the initial phase, 169 at S32 and ten at S64. It cleared
6,093,733 impossible activation bits and 89,206 residual-history hits;
CPU time ~146 seconds. Run the same command from §5 with
`source_fast.cpp`, TARGET=broad-target, QUICK=1, no ONLY64 and no
SHAPE_BUDGET to reproduce. These are selected reverse obligations,
not a global proof.

### Adjacent width-ratio union pilot

`ratio_group.cpp` groups contiguous child width-ratio bins instead of
height atoms. Its grouping key holds fixed the ordered state pair,
sign, atom, rank and activation label. The old inverse-ratio formulas
are evaluated using the outer endpoints of the union of the child
ratio bins, and the proof-box test accepts any child bin in that
union (with sign reversal on an arm swap). Success for the union
implies success for each constituent. Conservative failure bisects
the group. All other old reverse-proof logic is unchanged, and this
mode is restricted to the initial phase without local repair.

The 2,096,461 flags compress to 534,937 consecutive ratio blocks
(maximum 377 adjacent bins), compared with 1,278,687 consecutive
height blocks. A dense state-pair shard, ID range
[2400*419,2401*419), had 17,317 flags and 1,665 ratio blocks
(max 223), all accepted with zero deferred in both plain and
grouped variants. This particular plain check was already cheap;
no speedup is claimed from its elapsed time.

### Uniform local gap, not just a point-parameter gap

`leaf_uniform.py` strengthens §1 using the entire closed shape and
ratio intervals of two different failed leaf boxes (11 and 20).
The normalized coordinate is increasing in the past shape, so
outward arm endpoints use the respective shape-box extremes. The
projection of a sum over a ratio interval has its extrema at the
ratio endpoints. For every left cylinder, the range of right
coordinates that could represent a chosen target is therefore
enclosed by the corner values of (t+(t-x)/\lambda). An ordered
cylinder census rules out all matches. At depth 5 alone (154 and
166 arm cylinders), the two boxes have common excluded normalized
intervals of widths approximately 7.260709778873816e-5 and
7.507636479888522e-5 respectively, each containing a failed target
piece midpoint. This is a robust local obstruction throughout the
parameter boxes, not an exclusion in the classical spectra.

    python3 -BS leaf_uniform.py "$CACHE/chart" receipts/leaf-gap-original.json

The independent ordinary-state shape invariant on which source
eligibility relies is also replayed by

    python3 -BS shape_invariant.py "$CACHE/chart"

All 87 ordinary edges, 24 partial inclusions and the two entry
shapes pass exact integer/rational inequalities.

For a more expensive matched shard [0,70000), ratio unions reduce
29,193 flags to 9,466 blocks (9,826 actual attempts including
bisection). Both grouped and plain checks give exactly 464 deferred
flags, and byte-identical 414 pending cells. Wall 70.4s grouped vs
121.9s plain, CPU 68.1s vs 116.6s (~1.7x). Therefore the ratio
aggregation is worth retaining for the expensive initial phase,
although it is not a complete verification by itself. Reproduce with

    g++ -O3 -std=c++17 ratio_group.cpp -o ratio_group
    ALL_ROWS=1 IDMIN=0 IDMAX=70000 GROUP=1 INITIAL_ONLY=1 ./ratio_group \
      "$CACHE/chart" "$CACHE/rows" "$CACHE/bres" "$CACHE/lowres" \
      p0 p1 p2 p3 p4 p5 p6 "$REPO/research/2026-12-28-run/holes.txt" \
      < long-alarms > grouped-pending.txt

and repeat without GROUP for the matched plain check.

A conservative full source-aware replay can run `source_fast.cpp`
with ALL_ROWS=1, IDMIN and IDMAX for each disjoint contiguous shard
covering [0,1,478,232). No global claim until each shard finishes
with zero unresolved and totals across shards account for all
2,096,461 flags and all 5,769 history cuts. An alternative is
the old strict initial grouped replay across all shards, followed
by source-aware targeted final replay of the union of its complete
pending lists; the old strict initial successes remain valid under
the later source-eligible donor policy. This alternative requires
the complete initial receipts, not just the small samples here.

## 7. Whole screened-pending run and remaining global work

All 1,045 pending cells from the fixed 13,201-cell initial screening
were subjected to source-aware donor checks (no weak shape budget).
One was accepted initially, 979 at S32, 64 at S64; **one remains**:
row 1076066, atom156. These targets contain 337 selected flags and
1,066 selected history cuts (separate labels can share a cell).
The final residual's parent is row 1357581, rank5, hand
211312/23 swapped, with joint rules5/8 under history1. Source eligibility
cleared 14,574,008 activation labels and 348,771 history hits across
the sample. The exact bookkeeping receipt is `wide-bookkeeping.json`.

The remaining cell fails even with source-aware weak budget, more
precise local donor threat clipping, and S128. The deeper protective
subproblems are not merely numerically difficult either: the same
relaxed sum test on their failed leaves excludes five midpoints out
of 48; two closed shape/ratio boxes have uniform missing normalized
intervals of widths about 0.001843503676 and 0.003449205912 even
under the single literal duty 11221. This proves nothing about a
classical spectral gap. See `wide-residual-*.json` and
`residual_uniform.py`. For reproduction, run the preceding
`leaf_gap.py` on `receipts/wide-residual-local.log`, then pass the
result and the chart to `residual_uniform.py`. The latter is the
same uniform cylinder method with the two new leaf indices.
More aggressive cutoff2/long-hand search was stopped without
completion. The optional donor-local clipping prototype is saved
for diagnosis, not promoted to a complete proof.

The long plan's complete count is 2,096,461 flags on 1,121,218
marked cells plus 5,769 history cuts on 3,417 cells, with overlap 246:
1,124,389 distinct obligation cells. The 13,201 sampled cells contain
13,097 distinct obligation cells, 21,308 flags (about 1.02% of
global flags) and 1,066 history cuts (about 18.5% of cuts).
The rest of the obligations and the final root/entry replay are
not established by this report. A full run is likely to require
hours on one core; use the sharding or grouped-initial restart plan
above. Exact bookkeeping can be replayed with

    python3 -BS global_bookkeeping.py long-alarms \
      "$REPO/research/2026-12-28-run/holes.txt" wide-target
    python3 -BS audit_target.py long-alarms \
      "$REPO/research/2026-12-28-run/holes.txt" \
      receipts/wide-plain.txt receipts/wide-fast.json

The direct source-aware replay of the full 13,201 selected cells is
being checked separately as a control (not a global replay).

### Exact alternative contextual guard (not the long guard)

The last residual under history1 concerns route state6 then digits13
to origin8. Removing rule9 completely on this history reintroduces
noncentral upper bound 4.311576607154479788. The only ordinary
predecessors of state6 are states14 and32 via digit2. Exempting the
rule9 activation only when the actual recent history is state32 then
213 leaves exact upper bound 4.311575598043047331; exempting state14
then213 instead reintroduces 4.311576607154479788. These are exact
guard upper bounds, not closure. The two respective ordinary-source
shape hulls at state8 are disjoint. The finite-state checker
`history_guard_deep.py` keeps a literal recent-history phase in the
rooted automaton; run with `--skip 0,1 --exempt 32` on the long
rulebook. The candidate is weaker than the actual long guard, so its
proof obligations and endpoint must be treated separately.

The direct 13,201-cell control completed: all 21,308 selected flags
and 1,066 selected history cuts were checked in one source-aware
run. It has the **identical complete per-pass receipt** as the
screened-pending replay (1,044 pending after initialization, 979
accepted S32, 64 S64, same sole unresolved atom). Thus among the
13,097 sampled cells that actually contain an obligation, 13,096
have all selected obligations resolved and one remains. No proof
combination or extrapolation is needed for this sample.
See `wide-direct-fast.json`, `wide-direct-bookkeeping.json`.

The alternative recent-history exemption after state32,213 was
also tested with exact source-hull separation and additional shape
anchors at S64. The residual still fails. No new endpoint is
claimed from that alternative. It remains a useful structural
guard comparison: the high context cannot all be discarded without
losing the intended height bound. `history_exempt.cpp` is an
unsuccessful targeted prototype.

## Frozen source bundle and additional review

Unpack replay-package.tar.gz into a disposable working directory.
It contains the complete original report directory, sources,
receipts and its 116-file SHA256SUMS. The archive's SHA-256 is
bf59141d21d6a54f42b7dc4a14695cbad83a8b26210d86c301eaeafaf54fd7fd.
The separate root-guard.json and root-leaf-uniform.json are fresh
replays of the exact literal guard and the whole-box exclusion
against the same pinned cache. The latter is byte-identical to
the frozen source receipt. This remains a scoped experiment, not
a complete E11 replay.
