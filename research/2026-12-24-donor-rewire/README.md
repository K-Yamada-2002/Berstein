# Matched restart controls for proof donor rewiring (2026-12-24)

**Discovery-only change; no new spectral interval.** In an existing live
capture graph, a block may depend on already located but not yet locally
proved donor atoms. Try the exact geometric cover again using only the
locally proved donor mask; retain the old proof if this fails. If it
succeeds, replace the old captured dependency list while leaving the set
of locally proved target atoms unchanged. Collect the blocks no longer
reachable from the root, then continue ordinary proof discovery. Local
proofs can still later be invalidated; only a full fixed-table replay
establishes a closed result.

A cap in number of proof-row pops produces identical restart snapshots
for both variants. Both reconstruct the same ownership and reachability,
use the same input rows, geometry, root and subdivision (16, depth 5).
The only difference is whether the rewiring pass is enabled. Both
variants finish, and all twelve resulting closed tables pass the original
independent fixed-table verifier, with zero failures and the full root.

| Control | seed pops | No rewiring atoms | Rewiring atoms |
| --- | ---: | ---: | ---: |
| Bud | 200 | 90,603 | 90,641 |
| Bud | 1,000 | 89,834 | 89,663 |
| Bud | 3,000 | 89,881 | 86,827 |
| Petal | 200 | 62,590 | 62,331 |
| Petal | 1,000 | 62,607 | 61,850 |
| Petal | 3,000 | 63,881 | 58,407 |

Five of six matched comparisons reduce the retained atom count. The
largest reduction is about 8.6%, on Petal at 3,000 pops; the 200-pop Bud
restart is slightly worse. This is neither a universal optimization
guarantee nor a measured wall-time speedup. The underlying fixed-table
acceptance condition is unchanged. The exploratory Hazel application is
not closed.

Reproduce from the repository root:

    bash research/2026-12-24-donor-rewire/replay.sh "$(pwd)/research" /fresh/work-directory

The earlier verified control generator is in #114; the original fixed
verifier is from research/2026-12-20-width. C++17 and Python3 needed.
