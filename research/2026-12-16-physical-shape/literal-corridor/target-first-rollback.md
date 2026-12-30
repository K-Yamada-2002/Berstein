# Target-first rollback under a fixed derivative-ratio bound

2026-12-17. Same guarded donor and W as the parent corridor experiment.
The result is still finite and does not change spectral inclusion.

## What changed

Each node carries its actual two prefixes and its assigned **absolute**
target interval. Recursion propagates the entire union of verified
subintervals, rather than requiring one donor to cover an entire
abstract atom. When the chosen descendant fails, preserve the verified
pieces and send only the residual intervals to earlier ancestors.
An ancestor with a different literal pair is not treated as the same
proof state merely because its geometry and bin agree.

- Freezing all 166 old 17-ban leaves and asking for two more rounds
  with both arms growing gives 76 complete leaves and 78.13% of W by
  target measure (no search caps). Fraction checks found a genuine
  open hole in a fixed branch inside each of 12 sampled deficits.
  These may never be cured by more depth along that branch. Each of
  the 12 has an independently verified three-round local replacement
  from one of the first three ancestors. The initial exclusions and
  their partitions can be checked in the alternative split order
  in `audit_backjump.py`.
- For a full ninth round, roll back at most two steps on each old
  band first (164/166 complete). Then preserve partial certificates
  and roll back only the two remaining residual pieces until they
  close at the third ancestor. An independent Fraction sweep checks
  all of W with 4,658 new move checks and 3,418 final pieces. The
  five-ban control also covers all W at round nine after two residual
  repairs (4,983 move checks and 3,599 final pieces). These counts
  include paths re-proved from earlier ancestors. Deleting just
  the first region from the certificate rejects. The optional
  tenth-round trial leaves 73 of 3,418 pieces unresolved; its
  independently certified target measure is 95.6767% of W.
- The new nine-round 17-ban forest has 66 terminal pieces whose
  geometry and ratio bin match a recorded internal request. Only
  one passes strict original normalized-target containment.
  Replaying the actual legal continuation words rather than assuming
  a reusable chart state yields 11 successful one-hop transplants
  from 9,071 same-bin trials, no certified recursive return.

## Restoring a common ratio bound

The unbalanced nine-round forest is not a drop-in certificate for
the usual ratio chart. Of 3,418 pieces, 2,593 leave the
`[P^-155,P^155]` chart somewhere on their literal path, where
`P=509/500`. They account for 46.29% of W by length. Some terminal
ratios after orientation canonicalization are in bin −983.

Find the **first** out-of-chart extension on each such path, and
retry just that tail of the path within the fixed chart. For the same
total append budget of four, requiring both sides to advance repairs
2,584 of the 2,593 paths, leaving 0.43019% of W unproved under that
search. Permitting an identity extension on one side, but requiring
at least one digit appended in total, repairs **all 2,593**.
Therefore all of W has a nine-round literal hull certificate staying
inside the same bounded derivative-ratio chart at every step.
The independent verifier recalculates quantities from greedy CF tails,
verifies the old prefixes before each restart, checks all interval
unions, and validates the ratios on every accepted new step.
This identifies a concrete reason to permit one-sided progress.
For three of the five failed *single-step* both-arm requests (1171,
2527, 1888), an independent exhaustive union of **outward** hulls of
all potentially ratio-valid, budget-four descendants still has a hole.
This rules out repairing those immediate requests merely by reducing
the trimming margin. It does not rule out changing an earlier step
or using a longer append.

The resulting balanced forest has 3,480 terminal pieces, 568 with a
geometry/bin match (15 also with inward target containment). Trying
108,168 actual continuation transplants gives 230 individually checked
successes: 184 for one hop, 33 for two, and 13 for three. These are
bounded literal replays, not reusable closed rows. The exact successful
paths and their assigned target bands can be regenerated.

A separate tighter replay with one-sided progress stays inside
`[P^-75,P^75]` for all W: 3,183 of 3,185 out-of-range paths repair at
the first invalid step; restarting one extra step earlier repairs
the other two (912 and 95). This is an independently audited finite
certificate under the tighter bound, not a minimum possible bound.
Use `bash replay-backjump.sh --tight` to regenerate it.

If a closed construction were to give arbitrarily many such
extensions, the chart bound would force both arms to grow; see the
conditional contraction on the separate Lean draft #40. Here no such
closed successor system has been constructed. Fixed ancestor bands,
or a match of finite labels, do not justify extrapolating to zero
error. The original guard and spectral endpoint mesh have not
changed. No new interval, gap of either full spectrum, or registry
change follows.

## Replay

Run `bash replay-backjump.sh` (or append `--ten` for the slower
partial tenth-round trial). Only Python's standard library is needed,
with assertions enabled. Large search certificates are generated in
a temporary directory. `backjump.sha256` pins their exact ordering.
The scripts for experimental splits and the checkers are separate.
The nine-round baseline was generated against draft #95 head
`1d181cb64f9ff4c90b59b832961e68b8d16188a1`; upstream remains the same
read-only pin. For the next run, propagate normalized target bands
and chart constraints through the surviving handoff branches, rather
than adding more unbalanced lookahead layers.
