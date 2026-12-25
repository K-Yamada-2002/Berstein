# 25 December evening: short Hazel bans, dependency frontier, and neutral saturation

This is a discovery record. **No interval beyond the independently
verified Astra four-word extension is claimed here.** Verified
mathematical results from this evening are already on main:

- [#136](https://github.com/K-Yamada-2002/Berstein/pull/136): exact
  quadratic background maximum without ranked history.
- [#137](https://github.com/K-Yamada-2002/Berstein/pull/137): exact
  noncentral caps from the ordinary short bans 3211 and/or
  21123,31123, and six conditional entry bands.
- [#138](https://github.com/K-Yamada-2002/Berstein/pull/138): full
  independent replay of the original #127 result, including all
  19 initial ranked layers and all four-word substitution phases.
  Main interval registry updated to inward lower reach
  4.311801590503168319. The exact digit-language/finite guard and
  splice simplification is also included.
- [#139](https://github.com/K-Yamada-2002/Berstein/pull/139): exact
  algebraic lower reach B* itself using the equality-case splice.
  The registry rounding is unchanged; true component left endpoint
  remains unknown.

The following experiments use the short-ban charts. The charts were
regenerated from the unchanged original exact chart generator and
their root-binding and height bounds independently proved in #137.
All masks here are discovery-only unless a completely closed fixed
table is independently accepted. None of the initial runs closes.

## Root and frontier diagnostics

The old Hazel normalized table was remapped by the exact ordinary
state correspondence as a **heuristic preference** only; physical
hulls change when adding a word, so remapping is not mathematical
proof. Root-only checks with the unchanged original integer checker
accepted the four selected local rows in one box, using either the
broad candidate or the remapped old table. They did not prove their
transitive donor obligations.

Five initial exact-local discovery experiments were capped. The
following counts describe the final live captured blocks; the
greatest captured-dependency core was computed separately and was
empty in every case. A core of zero for a **particular selected set
of proofs** is not a proof that the candidate chart cannot close.

| language/variant | root atom | accepted local atoms | distinct demanded but unproved atoms |
|---|---|---:|---:|
| +3211 broad | 60729:81 | 989,926 | 1,444,162 |
| +3211 support+preferred | 60729:81 | 2,500,887 | 4,362,236 |
| +3211 restricted preferred | 60729:81 | 1,092,884 | 2,636,705 |
| +all three ordinary words | 24695:30 | 2,765,689 | 4,675,283 |
| +all three balanced alternative | 119833:51 | 1,501,451 | 2,956,341 |

On the broad 3211 checkpoint, four of the largest actual missing
rows require every one of 208 height atoms. Testing each row in one
batch, in 32-atom batches, and in 8-atom batches with the same fixed
candidate all succeeds locally. The union of captured donor atoms
is identical for all three batching sizes: 653,649,649,649 respectively.
This controlled negative result does not rule out other batched or
subdivided strategies; it does indicate that these four demands
are not caused by the local query batch size. The measured difficulty
is the expansion of the transitive dependency frontier.

The state-aware single-word screen used two deterministic periodic
witness paths in the relaxed graph (not the actual rank closure).
A short single additional word can greatly reduce the relaxed
background, whereas extending by a long cut on the already-fixed
period shifts the cap by very little. The float one/two-edge screen
is only a ranking of candidates. The independently accepted short
guards in #137 are the exact mathematical comparison; neither the
screen nor the conditional entry bands settle the spectrum below
the new endpoint.

## Alternate traversal on the broad 3211 restart

Starting with the exact same saved candidate deletions and all 19,416
live blocks, try alternate legal donor orders on failures and choose
the complete accepted capture with least new dependency score on
success. No acceptance predicate or geometric inequality changes;
every accepted capture comes from an exact local proof.
After 11,984 pops (actual elapsed about 901 seconds), 1,550,719
atoms are locally proved, with 1,427,390 distinct pending atoms,
compared with 1,444,162 before resuming. The local capture comparison
recorded 16,925 wins out of 177,663 alternative attempts and reduced
matched capture volume, but after transitive expansion the actual
pending-atom reduction is only 16,772. Again the selected block core
is empty. These separate metrics must not be equated.

## Reproduction layout

These are the actual exploratory source/diagnostic scripts. Some
historical scripts expect a staging directory named `rank22/short-trials`
with the checked-out repository in its sibling-parent `guard22`, the
older frozen width rows in `rank22/state/rows`, and compiled source
copies under `ordered/` or `pool-audit/`. All ordinary chart and geometry
inputs come from the existing exact generator; hash-pinned raw
checkpoints and inputs are retained for continuation. The source
provides full construction details and actual logs; figures from
exploratory floating screens are not verification evidence. Focus
checkpoint blocks record conditional local captures, not independent
closure acceptance. No search outcome in this directory is entered
on the interval ledger.

## Fixed-demand neutral saturation

The previous proved-only saturation allowed donors from the subset
already locally proved. Here freeze the **whole transitive demand
mask**, including pending atoms, and independently ask whether the
missing targets can be covered by that mask without requiring a
single new donor atom. A successful captured proof can rely on another
pending atom: it is only a local implication, not a closed circle.
Failed local queries leave the candidate intact. Whole rows are
attempted first, then failed target ranges bisect down to four atoms.
The fixed donor mask does not change during this pass; disjoint target
rows can therefore be tested independently in parallel. After
verification, graft only the accepted, disjoint pending target atoms,
preserving every original obligation. This is a discovery strategy to
reduce the frontier rather than extend it. In particular, it can
discover groups of mutually dependent local covers that proved-only
saturation cannot discover in that pass.

A matched control on the same first 128 priority-ranked pending rows
accepts 8,908 target atoms with the proved-only mask, versus 22,178
with the whole demanded mask: 2.49 times the local target gain. Do not
treat the elapsed times as a matched performance comparison, since
other simultaneous tasks differed. Both use the same exact chart,
baseline deletion mask, local proof predicates and splitting rule.
The compact 64-block positive sample in neutral-sample.json contains
the exact target and donor runs and the projected baseline
wanted/proved rows. The sample's 2,243 distinct targets are all
pending in those projected rows, and every donor is already demanded.
The checker recreates the short-ban chart, independently verifies
the combinatorial projection, and gives the separately audited
product verifier **only that block's donor mask**, not a full
candidate. All 64 sample blocks passed. This is reproducible without
the large exploratory checkpoint:

    python3 -BS research/2026-12-25-evening-short-frontier/sample-check.py

A projection is a supplied fixed input; the full baseline checkpoint
and actual pool records are retained as exact replay data. The
sample is not a certificate for a globally closed table.

All actual captured pool blocks were independently replayed: 38,850
of 38,850 accepted, 471,338 targets, 55,455,858 donor-atom uses.
The separate exact bitset audit verifies disjoint pending targets
and zero new demand. After grafting, the wanted total remains
2,434,088 and the proved total rises from 989,926 to 1,461,264;
missing atoms fall from 1,444,162 to 972,824 (32.6%). The selected
block core still has zero atoms, so this is conditional progress, not
an interval. The matched proved-only control's independent local replay
also accepted all 832 blocks (8,908 target atoms).
The method and reproducible compact local sample have been integrated
in [PR #140](https://github.com/K-Yamada-2002/Berstein/pull/140),
with centralized method record. The original 128-row wanted capture
also matches the portable main source byte for byte.

The ongoing continuation can invalidate some of these local proofs
when later candidate deletions remove donors; the neutral gain is a
strict fixed-mask result, not a promise of monotone progress across
subsequent changing masks.

## Continuation after neutral graft

Resume the ordinary reverse-dependency engine from the combined,
independently audited neutral checkpoint, retaining the baseline
candidate and deletion list. 8,192 pops, 50,866 exact local checks,
8,997 newly deleted atoms. Final 1,438,386 locally proved atoms,
22,632 pending row demands, 1,298,352 distinct missing atoms. The
greatest selected local-block core remains empty. The later changes
therefore consume part of the fixed-mask benefit, but the distinct
missing count is still 145,810 below the pre-graft 1,444,162
(about 10.1% fewer), while the total demand has also grown. No
closed root or disconnected island was obtained in these runs.
The precise fixed-mask improvement is the separately verified
32.6% result, not the fluctuating continuation metric.
New neutral-resumed checkpoint SHA256
dc7155b53c5e02c9c04cef59b442ccd0df1e2ec4e7e6e0bde2437462a2b668d1.

Actual evening research began at 22:03 JST, the original rank replay
resumed at 22:05, full four-word closure accepted at 22:49:13,
and the neutral continuation capped at 23:11:56. Approximately
69 minutes of elapsed substantive work before final archival,
including simultaneous distinct numerical investigations. The
published interval, exact equality-case lower reach and conditional
short guard results are distinguished above from the still unclosed
frontiers. No time was added solely to meet an effort target.

## Retained restart data

The complete stable base trial snapshots, charts, raw candidate and
preferred tables, masks, deletion lists, source and logs were archived
at SHA256
`df39ee63c1142a199c2af01dfeb6be8c545853e397e2ba041aab7d46e31054e5`.
The verified fixed-demand pool, full audit receipt, graft and capped
resumed checkpoint were archived separately at SHA256
`e592633f34e9e1d5792f5286bf4c07cc156f4c0f063d8efda98286ea2619cf65`.
Each archive contains a per-file SHA256 manifest and is retained for
subsequent continuations; the archive hashes are not stand-ins for
certificate acceptance. The independently reproducible compact local
sample and exact method are on main (#140).
