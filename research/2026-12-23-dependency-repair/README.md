# Demand-driven exact reverse dependency repair

2026-12-23 JST. Main discovery pin bf34db7ee7ca3d090256984c4760219d291be32a.
Uses the [capturing verifier](../2026-12-22-batched-closure/worklist_verify.hpp)
and the existing fixed integer verifier. No new spectral interval
is claimed by the positive controls here.

## Change in the algorithm (not merely different depth)

The original search computes successive whole-table deletion sweeps.
The dependency extraction of December 22 starts with a known fixed
closed table and explores only the rows needed by an entrance.
Here the starting table need not close; it can even contain all
height atoms in every row.

Maintain a candidate mask and a set of demanded height atoms. For a
particular batch of demanded atoms, the exact inner-cover query
provides a successful block and the (possibly cyclic) finite list
of child atoms it used. Add those atoms to the demand queue.
If a query fails, bisect the requested height atoms until a single
failed atom is isolated. Removing it is a heuristic pruning step for
discovery, not a proof that this band has no interval.

Maintain a reverse dependency index from donor rows to all live proof
blocks. Only blocks that used a removed atom, or contained it as a
parent atom, are invalidated and requeued. All other successful blocks
are preserved. Adjacent recorded donor bands are merged. When a child
failure removes an atom again, every dependent block is invalidated.
This avoids restarting from an entrance and looking at all its
dependencies after each failure. The bisection strategy limits the
number of small blocks made when a grouped query fails.

If the queue empties and the fixed root is still present, the algorithm
emits the demanded surviving atoms. Every retained block requires only
surviving, verified atoms in this finite table. The output is nonetheless
only a candidate until the **original fixed integer verifier** accepts
all of it. In particular, no negative conclusion follows from a root
being deleted, finite depth, or a resource limit.

## Exact positive controls

For Bud, root row 1593, height atom [2,3]/36, shape subdivision 16,
maximal total depth 7:

| Initial mask | Result atoms | Candidate wall time | Original verifier |
|---|---:|---:|---|
| Previous known closed table | 167,893 | 2.85 s | 0 failures |
| All 7,200 rows and all height atoms | 180,139 | 90.69 s | 0 failures |

The second control used 35,064 demanded-row pops, 161,560 exact
queries, 19,195 candidate atom deletions and 33,506 invalidated proof
blocks. It recovered a genuinely closed finite subtable from scratch,
not merely extracted from the previous certificate. The resulting
table was then separately verified across its 6,374 nonempty rows.
This is a new certificate of an already established Bud band, not
a new interval.

Run `bash research/2026-12-23-dependency-repair/replay-bud.sh work/new-bud`
with a new working directory; Python 3.10+, C++17. The output masks
are regenerated; the full fixed-verifier outputs are retained in
the two JSON files. Candidate running time depends on the computer.

## New root trials

The method was then tested on the new Hazel 13-ban language and the
short CP26 background. The structural change allows a direct exact
search of selected physical entrances without waiting for a complete
floating-point fixed point. These open experiments are documented
separately; until a resulting table passes full verification, they
have no interval consequence.

## Checkpointed global search

Long full-chart exploratory calculations previously wrote the candidate
only after all requested sweeps. [checkpoint_discover.py](checkpoint_discover.py)
generates a version of the original finder which saves the latest
complete sample/box sweep atomically when BERSTEIN_CHECKPOINT_PREFIX
is supplied. The small Bud test compared the final output against
the checkpoint and resumed from an entire prior table, with both
checks passing. Checkpointing changes no mathematical acceptance
condition; resumed search is still only candidate generation.
With a sample checkpoint, use the stage loader with fixed-state
count equal to the full chart state count; to continue sampling all
rows, set BERSTEIN_SAMPLE_ALL=1 and BERSTEIN_SAMPLE_OFFSET to the
saved pass number. If going straight to box sweeps, use zero sample
sweeps. The ledger/cache is regenerated and outputs are reverified
independently. This avoids discarding many minutes of exploration
if a run must be interrupted before convergence.

```sh
python3 -B research/2026-12-23-dependency-repair/checkpoint_discover.py /tmp/discover-checkpoint.cpp
g++ -O3 -std=c++20 /tmp/discover-checkpoint.cpp -o /tmp/discover-checkpoint
```
