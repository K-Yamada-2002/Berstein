# Proved-only saturation before expanding the donor graph (2026-12-24)

This is a **discovery method, not a new spectral interval**. The earlier
rewiring method replaces already locally proved target blocks using
different donor captures. Here we instead first add currently pending
targets whose exact geometry is already covered by the existing locally
proved atoms, avoiding new unproved dependencies. Failed targets remain
pending; the pass never deletes them. Iterate until no additions or the
discovery budget is reached. Then use ordinary exploration with its
larger legal donor candidate. Optionally combine with rewiring.

The same fixed 3,000-pop seeds as PR #116 and original verification kernel
provide matched positive controls:

| Control | Ordinary resume | Rewire only | Saturation only | Both |
|---|---:|---:|---:|---:|
| Bud | 89,881 | 86,827 | 85,217 | 84,305 |
| Petal | 63,881 | 58,407 | 60,775 | 59,502 |

All four new masks pass the independent original fixed-table verifier
with zero failures and contain the complete root. The old control results
are in PR #116. Saturation is not universally better than rewiring
alone (Petal). A local success cannot be considered a closed proof; all
remaining dependencies must ultimately be covered. No claim of measured
wall-clock speedup, interval extension or global obstruction.

    bash research/2026-12-24-proved-saturation/replay.sh "$(pwd)/research" /fresh/work-directory

Requires C++17 and Python3.
