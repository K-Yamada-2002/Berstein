# December 3, 15 JST research: short bans and a width-normalized comparison

Exploratory only. Main is c6f7a08f8f304affacc219cda27c7fd6fd7fed61. Confirmed
inside reach of the component containing 4.52 remains
(3605320-13996√10)/814203. No new interval or unrestricted gap is claimed.
The independently audited #44 fixed family is untouched. The pinned upstream
resources are read-only.

## Four exact initial graft portfolios, not closure

Decimal sample heights are rational search targets near already known exact
points, not a claim that the rational targets themselves are spectral.

- With {1312,2131,313}, take 111321113221322 / 121331211131122 outward and
  target 4.3736481600008545. The simpler {131} cannot reach
  [4.373648142,4.373648169] at root 111321 / 121331.
- With {1312,1313,2131,3131} or {131}, take
  11132111233 / 12133132211 outward and target 4.373644842167253.
  The three-word language above cannot reach [4.373644765,4.373644883]
  at the same root.
- With {13,31,33}, take the 4.12-side collar graft
  1222222121 / 222123222 and target 4.120021734836991. Different collar
  prefixes and guard assumptions are not interchangeable.

Run short-exact.mjs to recheck the relative negative controls. Nodes are
balanced by comparing denominators and pruned on exact rational tail hulls.
A missing outer interval is a relative exclusion; the converse is false.
The positive results there are finite outer screens.

Generate each chart with #44's generate-selective.py, memory 2, depth 4,
spine 10, width 140, pitch 51/50, shape-steps 0, grid 32; atomize and add
balanced pairs at 3/2. Run grafts.py with the stated target, prefix pair
and total depth 38 (three-word), 34 (single/four-word), or 32 (collar).
Each retained root entry binds an entire rational band on the trial mask,
but says nothing about infinite realization. At 12,000 *processed* cells
the broad portfolios retained 9/12, 12/12, 12/12, and 9/9 start atoms
respectively. Unset reachable atoms: 133,169; 132,260; 144,752; 88,889.
Important: a capped scope can still eliminate a currently surviving atom.

## Exact rejection at a single synthetic geometry

A comparand proven to overlap at every permitted shape and ratio must
overlap at the simultaneous shape midpoints and an interior dyadic ratio
midpoint. At that one parameter choice we enclose every endpoint from
the original tail bounds with checked dyadic arithmetic. The sweep
only rejects a pair if these enclosures are disjoint. It then tests the
surviving vertex pairs in the original order and uses the original
uniform exact comparators to accept. This is not a floating-point gate.
The first 2,500 W13 broad visits gave byte-identical checkpoints with and
without the sweep. The sweep did not speed up that positive case, but
the failure-rich 2,800-visit collar check gave byte-identical states with
wall time about 13.9 s versus 7.1 s on this run. Shared loads differed;
not a production benchmark. Caching per-geometry scale factors likewise
matched the W13 checkpoint and was not faster on that control.

## Normalize by the whole cylinder width instead

For F_r(x)=x/(1+rx), endpoints u<v of the actual legal tail cylinder,
and a prefix parity sign σ, the normalized position difference equals
σ (F_r(x)-F_r(y))/(F_r(v)-F_r(u)). Its direct factored formula is

  σ (x-y)/(v-u) * (1+ru)(1+rv)/((1+rx)(1+ry)).

This exact identity weights the two arms by their *physical widths*
rather than by derivatives at one endpoint. A simultaneous parity flip
thus sends the normalized height t to 1-t with the same width ratio.
Swapping the arms sends the ratio to its reciprocal while keeping t.
The two involutions commute. In the width model, use both only when
the shape charts, widths, atomic bands, and legal transitions have the
required conjugacy. Do not use an old derivative-based seed/ratio bin
in a width chart. Separately audited data equality under simultaneous
parity flip: 1,262 collar, 5,828 three-word, and 6,904 four-word legal
transitions. Direct rational corner/midpoint stress checks of transformed
shrink factors: 57,288; 273,696; 324,792. These tests are not a proof of
full table closure or a substitute for input semantics.

The width runs use memory 2, depth 5, spine 0 (to avoid asymmetric
spine pruning), shape-steps 0, width 140, pitch 51/50, grid 32. Only
open rectangles on the invariant input shape are assessed. A width
scope should be expanded to ordinary atoms and independently replayed
before treating any successful scope as a theorem.

## W13 recovery and an ablation

Cloud state rolled back. Restored all four pinned #44/W13 input,
optimistic mask and demand hashes from the frozen files, including the
exact 80-state suffix product. Rebuilding the exact saved batches is
in progress. A strict subfamily of the already checked first 30,000
broad cells was tested rather than counting those as a global proof.
The narrow root (atom 1047394) was in that visited set, but the induced
343,364-atom seed eliminated it at cell 146, after 540 losses. Taking
only rows seen so far is not a candidate proof. Wider W13 continues
independently.

Substantive work began at approximately 05:59 UTC (pinned reconstruction
and the separate exact short-graft model), first long replay at about
06:01 UTC. CPU times and overlapping runs will be summarized separately
at terminal status. No paid computation or upstream change.
