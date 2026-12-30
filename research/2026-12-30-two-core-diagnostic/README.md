# Independent two-core feasibility and alarm audit (2026-12-30)

**Scope:** no new interval claim. The two active eight-digit words from owner #152,
`17:11312112` and `21:21311231`, have candidate noncentral ceiling
`H₂=(16867−107√10)/3834≈4.31106841167500871452`. We independently validate
that ceiling and all-2 padding, the finite width constraint, and the exact new
alarm input to a proposed covering replay. The closed cover has not been shown.
The fixed entrance stems are `111111` and `1231`, as in Hazel.

## Source and geometry pins

Owner checkout `443542328f41d41fa0f630e4a5a6fd294cac20e4`; fixed upstream
`3d149dc34f94e67fee0bd2a9a51642a9ba8fd537`. The prior independent 19-layer
replay cache is reused, not regenerated. Its four member SHA-256 sums are:

```
8ebf9c3df98756f5f58741be21344aa61a2c9217ef153b046f2f0f9d34a775fd  chart
97828b0f11b1209d6d0a7ffa5136442d3b136cfb56a0014da17242367651b3f0  rows
3f81a05b2bf7be8916d799b8fe843f592fa6e390abbf4ddd9cee9388e85a9935  bres
7f633d103575bce716f580c66daa387e47aba6cc73cea824787d24f62d13c858  lowres
587950b23f475a37490331863f15b54149a739a24dfa4e1d347ee9717db44d21  old E11 alarms
```

## Width diagnostic: choose what to implement next

`short-comparison.py` independently enumerates every old-chart path/end
through total eight digits, including restricted terminal menus and the
actual immediate predecessor of each core. It uses the already-reviewed
exact diameter enclosure (`audit_landings.Chart.diameter`) and the finite
ratio necessary-condition method. Each path must include the trigger, and
at most the complementary remaining digits can be placed on the other arm.
The min ratio is `97770352357/1099511627776`. For an old hand of total ≤8,
if x is the monitored-arm width factor and y the other factor, then x/y
must be at least rmin². The bound used is an outward upper bound on U*x/(rmin*y)
with U=2^80, taking max over all admissible starting states and complementary
word lengths. A rejected case is impossible in the abstract width boxes.
Accepted cases are only possibilities, not approved table moves.

| length family | words (start state) | min remaining at a possible old landing |
|---|---|---|
|8|17:11312112 / 21:21311231|3 / 3|
|7|17:1131211 / 21:2131123|2 / 2|
|6|15:131123 / 17:1131211|1 / 2|
|5|15:13112 / 21:31211|0 / 0|

The exact path/end enumeration has 531,071 tests, wall 27.29s; independent
comparison with original `widths` adapted to allow small remaining ranks has
same 3+ digit result for the 8-word pair. Both 8-word cases reject any
terminal partial prefix ≥6. Their counts for 3,4,5 are (84,42,35) and
(84,34,11). Long replacement hands must keep the existing terminal active-run
≤2 restriction; a full trigger/core entirely inside any longer hand must
also be forbidden explicitly, as it can complete before an interior reset.

The shorter cores are fundamentally different for this verifier: rank 2/1
landing flags require corresponding lower-layer support, while 5-core bans
can complete in a single width-compatible hand. `width-witness.py` gives
actual chart paths (not necessarily adopted old proof hands) with rigorously
compatible width ratios throughout the abstract shape boxes: `213112` +
`13` from states 0/0, and `131211` + `13` from 7/0. In each case the complete
triggered forbidden word is read. So a simple search avoiding terminal
suffixes cannot be assumed to handle the 5-core case.

## Independent cap and padding

`implication.py` independently walks every literal old rule from every specified source state and checks it contains one of the two exact state/word pairs. All eleven rules are implied; the new pair is not in addition to eleven unrelated restrictions.

`independent-guard.py` does not call the original graph builder or extrema
routine. It constructs live `(ordinary state, set of active prefix matches)`
states from roots 1 and 32, keeps every overlapping partial occurrence, and
rejects full words. Result: 47 live states,117 edges. For every variable
edge labelled 3, build the graph of inward (reverse) readings and outward
readings; reverse graph can cross either fixed connector and continue in
opposite forward arm. Alphabet-greedy extrema track the reachable subset
and the continued-fraction parity, so the resulting preperiod/period is
exact. Every possible variable noncentral 3 (38 edges) is bounded via the
two independent extremal tails. All but one candidate strictly below H₂,
as certified by 160-digit rational CF enclosures using final tail [0,1]
and a 100-digit rational bracket for sqrt(10). The one tie has exact tails
`121123;1323` and `11232;3132`; solve their quadratic fixed points and apply
prefix matrices over Q(sqrt(10)), obtaining exactly H₂. The only fixed
noncentral digit 3 is in right stem `1231`. Its inward `213111111` and outward
`1` prefixes both odd, hence minimum remaining root tails maximize them;
their strict upper bound is certified by the same enclosure. All 1s and 2s
have height <4.

All 47 states can reach the state16 all-2 self-loop in ≤4 digits. Thus any
realization of a central t≥H₂ in this pair language is a Markov realization;
truncate farther along both arms, append padding paths and arbitrarily long
twos, then concatenate increasingly long such central blocks with increasing
2 separators. Every fixed-radius window far enough belongs to one padded
realization or all twos; uniform CF continuity makes limsup ≤t and central
heights converge to t. This proves Lagrange inclusion **conditional on
realization of t**, not that the realization exists for each t in a band.

## Exact flag generation and separately implemented projection

For s=0,1,2 use conservative width inclusion. For s=3,4,5 use the exact
width allowances above. Remaining p=8−s; a rank >p could complete the
forbidden word, so scan the complete p-layer residual files (`bres` for
p≥5, `lowres` for p=3,4). Compute outer normalized hull of the suffix in
closing state t and all length-four opposite-arm cylinders. Mark each
height cell whose closed domain intersects some projected sum. The side
reflection and ratio upper/lower endpoints agree with the existing chart.
No flags occur on entrance row 62405. This is a conservative *candidate*
flag set in the fixed chart; extra policy restrictions or other deletions
are not installed. The new verifier has not yet globally proved avoidance.

`alarm-pilot.py`: exactly 1,167,207 flags, 70.26s. Relative to previous E11's
2,512,758 flags this is 46.45%. Of the new flags, 1,139,724 (97.645%) have an
old flag on the same row/atom/arm; different forbidden suffixes mean this
is **not** a justification for reusing old acceptance receipts. Crucially,
distinct (row,cell) targets are 1,146,961 versus old E11 1,129,096, an
increase of 1.582%. The reduced number of flags is mainly removal of
multiple instructions on a cell, not a reduction in the number of cells;
there is no proven total runtime saving. See `pilot-census.json` for both exact
censuses.

`independent-alarm.py`: separate direct CF rational recurrence for normalized
hulls and exact projected interval-union bit masks for all height cells
(replaces interval binary search). For each rectangle, the two ratio
endpoints give extremal projection; the integer cell span is
[ceil(min projection)−1,floor(max projection)] clipped to 0…207. Every one
of the 1,167,207 lines was checked against the first generation in order;
byte-identical SHA, 152.44s:
`619d062bed0dd67afcd772c7a911b57e7cf24133174dafb7d9e63757ff0cd967`.
The rank and width data are shared; the arithmetic and projected cell test
are independently reconstructed. Sorted plan SHA:
`3692d43c11ea4afdbe0fea172f4d7801ee187494c55a8e3b125958336da70787`.

## Finite outer check, not a cover proof

`probe.py`, `fast.py`: using the candidate pair graph combined with owner
11 restrictions (already implied by the pair per owner reduction), form
rigorous state-tail convex hulls by alternating greedy 90-digit enclosure
and extend from both actual roots. Outward-round leaf sums on 2^−58 grid.
At depths 5…11 none of these **outer** approximations has a hole in
[4.311068411675008714521,4.311350055452570359]. At depth11 there were
132,294/128,771 left/right leaves and 18,570,190 heap advances. `fast.py`
can skip directly to furthest right end in each fixed-A sorted B list as
long as the corresponding sum start is ≤currently covered endpoint; this
was matched against direct streaming heap enumerator at depth8 and 9
(no gap in either). Depth12 interrupted to keep resources free for primary
research. A gap in such an outer approximation would exclude a value only
from this model. No gap in a finite approximation does **not** prove a
nondegenerate interval.

## Direct pilot (not a global verifier)

`make-pilot.py` derives a two-rule checker from old `escape/check.cpp`,
adds activation at digit1/state21 as well as digit2/state17, accepts
8-digit cores, and explicitly rejects every replacement word that contains
an entire triggered core. It scans only a parameterized row range for
receiver duties while keeping all flags for globally constrained donations.
Initial full-size S16 attempt under 1GB virtual limit ended `bad_alloc`.
`make-compact.py` produces a strictly scratch-only version with compact
unsigned-char interval endpoints (checked range 0…208 before conversion),
S8 shape subdivision and two conservative proof attempts (never treating
coarser grid as evidence of failure of the mathematical model). The full
proof semantics and input completeness have not been independently
reviewed in every code path; treat all pilot outputs as diagnostics.

Compact pilot completed on the 126 flags in receiver rows [1,353,000,
1,354,000). Initial reverse check deferred 21 (105 accepted); S8/8/cutoff4
whole-cell pass resolved 5, S8/12/cutoff3 local pass resolved 2. **14 flags
remain**, all distinct cells, all rule T with two core digits read, all
geometry (38,18,sign1). Final status 1 (unresolved atoms), 3m23.8s wall,
1GB virtual-space limit. First exact failed parent diagnostic: 271810 rank1
with 121/empty, activating at state7 then reading core 21. It is a stopping
point for this chosen pilot geometry, not a proof of impossibility. Full
raw and log, census, and parent rows are in `compact.raw`, `compact.log`,
`pilot-census.json`.

## Reproduction

Arrange sibling `reserved/` (pinned owner checkout), `rescache/state/`
(pinned rank data), `e11/alarms` (pinned prior E11 flag plan regenerated
by owner `research/2026-12-29-reserved/verify.py` preparation), and this
folder. Run from this folder. All scripts use Python 3 stdlib. Output JSON
wall time differs; all substantive counters and hashes should match.

```sh
python3 -BS short-comparison.py > short-comparison.json
python3 -BS width-witness.py > width-witness.json
python3 -BS independent-guard.py > independent-guard.json
python3 -BS implication.py > implication.json
python3 -BS alarm-pilot.py > alarm-pilot.json
python3 -BS independent-alarm.py > independent-alarm.json
bash make-plan.sh
python3 -BS fast.py 8 9 10 11 > fast.log
python3 make-pilot.py
python3 make-compact.py
g++ -std=c++17 -O3 pilot-tree/research/2026-12-28-escape/pair-compact.cpp -o pair-compact
(ulimit -v 1000000; ./pair-compact ../rescache/state/{chart,rows,bres,lowres} 1353000 1354000 < pair.plan > compact.raw 2> compact.log)
# Exit1 expected because the selected subset is not fully solved.
python3 -BS pilot-census.py > pilot-census.json
```
The 18 MB raw flag files and compiled binaries are deliberately not required
for the source/receipt package; regenerate with hashes and pinned inputs.
