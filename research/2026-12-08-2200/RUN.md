# 2026-12-08 evening run: disposition and how to resume

No new full-spectrum interval, component endpoint, or classical gap was
proved in this run. No numerical change was made to main, the figure,
or the interval ledger. The previous left limit g remains the last
proved connected reach; it is not asserted to be the true endpoint.
The [physical frontier proof](FRONTIER.md) explains why just extending
a finite entrance cannot lower the uniform B18 guard. A different
guard or a rule selecting good witnesses is needed to turn a newly
reachable central height into a Markov value.

The completed exact 4.1-side experiments are in [README](README.md),
[ADDENDUM](ADDENDUM.md), and [NESTED](NESTED.md).
Different roots in the same binary model put actual high-dimensional
sets in the entrance-specific gaps. A still smaller hole is missing
from the *whole* one-3 binary-tail model, with exact quadratic
endpoints, but contains a dimension-one compact subset realized with
two 3s. These are neither interval inclusion nor classical
exclusions.

## Major runs and limitations

- The broad B19+1213111312 replay reached 1,360,000 scoped cells.
  The fixed chosen-witness graph from that snapshot has no closed
  chosen core. This does not exhaust alternative successor covers.
- The B19+1311131212 replay was killed under joint memory pressure.
  Its last intact original checkpoint is 1,240,000 cells. A changed
  frontier-first queue plus live inverse compaction then reached
  1,330,000; the queue grew and none of its chosen roots closed.
  The matched narrow control used identical scheduling, and produced
  a byte-identical checkpoint and mask after 15,000 further cells.
  It did not show a peak-memory improvement. The unmatched medium
  run is not a performance comparison.
- The restored B19+3121212131 search reported 280,000 cells while its
  next temporary checkpoint was incomplete due to a full scratch
  disk. The last intact original checkpoint is 240,043. Compact
  deltas preserve changes to the admissible mask, not all live
  witness dependencies nor a proof.
- The B18+3111312 four-chart physical entry retained a good directed
  guard but did not close. The separately compiled stock driver
  validates all 27 recorded causal requests and removes the deepest
  demanded row. A three-chart trim later loses another two demanded
  atoms in the search log at 275,622 cells; its independent causal
  replay is not claimed complete. At the tighter seam straddling g,
  one one-atom candidate reached its cap without closure, and the
  other lost the required root. B18+212131 and B18+312121213 are kept
  in the machine receipt with final or latest statuses distinguished.
- With short bans, `1313,312,3131` gets into the initial physical
  window but the stock replay eliminates a demanded root. On the
  same narrow target, `1313,21312,3121,3131` at depth four and five
  each reach their respective cap with no closed certificate.
  A depth-four `131,3121213` probe has the same limitation.
- Full ternary recurrence/exclusion checks including shared-tail
  comparisons (and a new directed inverse that propagates the
  prescribed mark height and rival constraints) produced no classical
  exclusions. The inverse tightened tens of thousands of rectangles
  but changed neither processed-node nor unresolved-leaf counts in
  the six matched tests. A separate exact rational rounding check
  tested 9,680 cases. Five coarse finite outer-cover tests at one end
  of g also remained unresolved even after changing scale; a capped
  outer search is not proof of presence or absence.

## Durable data and repeatable checks

The timestamped [job receipt](receipts/numeric-job-status.json)
distinguishes elapsed wall time from concurrent per-process timings,
observed exit status from capped work, and live counters from saved
checkpoints with pinned input and mask hashes. Local compact loss-only
deltas can seed another search when expanded against the named
starting masks. They cannot stand in for replay of the stock
successor checker.

A next run should start with guarded witness selection on a
known-positive B18 central chart, not another larger physical chart
in the unchanged language. A useful acceptance gate is to change
only the competing-position rule and see whether the same chart at
g and a matched window below g close under independently checked
restrictions. At 4.1, distinguish joint root coverage from a test
of one exact entrance, and include two-3 candidates when testing a
putative one-3 hole. A full classical gap would still require
exhausting all other configurations independently.
