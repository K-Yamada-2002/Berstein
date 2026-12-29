# Expanded representative graph and actual fixed-height paths

Starting from the previous 73-row representative bank, enumerate
outgoing moves of total positive digit length at most five to *any*
live row of the same frozen unclosed donor. Expand the bank breadth-first
with the exact physical height and stems of the first arrival at each
new row, capped at 150 rows. All originating representatives are
verified finite-path points. Each added representative is bound to a
previous exact accepted branch.

The full bank has 252,812 pair evaluations and 381 restricted edges.
The independent corner-arithmetic check reproduces the row membership,
representative provenance, all candidate counts and all edges within
the 150-row bank. Successive deletion of rows whose representative
cannot move to a surviving row removes
44, 28, 17, 14, 11, 7, 6, 4, 2, 2, 1, 1 rows, leaving 13 (8 from the
original 73). This necessary-condition graph now has cycles.

But a row edge at one physical representative does not imply that an
arrival uses the same physical representative of the next row.
For each of the 13 survivors, keep its exact height and actual
left/right stems at every transition. Explore all depth-five legal
moves to the 13 rows, without resetting the projective configuration.
For horizon 12, all 13 searches fail exhaustively, with 89 expanded
nodes total and longest actual path of only six returns. No cap is
reached. Direct homogeneous arithmetic and separate corner-evaluation
transport give byte-identical actual-path receipts. The finite
representative graph's apparent cycles therefore do not certify
an infinite path for any of these points.

Thus no family contained in this *fixed 150-row bank* can supply a
robust depth-five continuation **if each selected source subset
contains its designated exact physical representative**. It must
first pass the graph peeling, and then all remaining representative
paths would have to continue indefinitely, which they do not.
This is not a claim excluding a bank with different representatives,
subcells, longer moves, other rows, or other geometry; no spectral
gap or new included interval is proved.

`bash replay.sh /path/to/Berstein` checks the full restricted graph
and both actual-path replays. Add `--regenerate` for the complete
initial 150-row construction. Input donor, geometry and entry guard
are the pinned prior unclosed F4 data identified in the parent README.

## Structural reason the coarse graph misleads

At the last state of a longest actual failed path for each of the 13
surviving points, all 13 still have 5–17 legal destinations **outside**
the 13-row bank. Two separate exact transports give precisely the
same earliest depths, destination sets and rational coordinates
(the witness selected among tied moves may differ). In each terminal
row compare the arrived point to that row's designated representative.
The normalized angle changes by at most about 5.2e−11 and the small
width fraction by at most about 0.020, but the scaled height right-hand
side changes by up to about 0.740. This makes the row-only abstraction
especially coarse in height, rather than showing failure of all
possible continuations of the physical point.

The exact follow-up refines representative row labels by elementary
height atoms. An edge is retained only if its actual arrival lands in
an active atom containing the target row's designated representative.
Of 381 row edges only 289 remain, and peeling removes all 150 vertices
(72, 28, 20, 12, 9, 5, 2, 1, 1). The atom-level diagnostic is narrower:
it concerns a bank restricted to these designated representative
atoms; other atoms and new donor rows remain available.
