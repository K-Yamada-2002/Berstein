# Eight joins instead of 103

This is a shorter physical graft for the **same** interval proved in
[#35](https://github.com/K-Yamada-2002/Berstein/pull/35).
It reuses the identical frozen mask of 6,545,435 rows and does not
replace or reinterpret the main interval registry.

At a fixed concrete pair of prefixes, read successive adopted
elementary types as one run before mapping to the physical coordinate.
For instance, the first row uses outward prefixes `122112` and
`133211`, and the inclusive type run 1–30. The elementary intervals
share exact dyadic endpoints. Their union is the whole interval
from the first lower endpoint to the last upper endpoint, so
only those two outer endpoints need inward rounding.

There are eight exact inward root bands. For each row,
`grouped-roots.json` appends the last inclusive type index to the
original root row format. The checker verifies every intervening
adopted byte, exact equality of adjacent elementary endpoints,
ratio and shape binding, and the joins of the resulting physical
bands. The separate raw verifier checks each rooted guard anew
at the smallest required rational height. The eight bands cover
$[4.468395306,4.47197]$.

Run `bash research/2026-11-27-nine-floor/grouped/replay-root-runs.sh`
to check this simplified second stage. It regenerates the same
input and verifies both SHA-256 identities. For a replay of
global successor closure as well, use the parent directory's
`verify.sh`. No new interval is claimed.
