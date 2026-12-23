# Patched Lean verification of the connecting bands, 2026-12-08

All new runs below used the same exact source pins and immutable input
hashes in [bridge-receipts.json](bridge-receipts.json). Adopted-row counts
are counts in each separate table, not counts of distinct real intervals.
The checker builds all ratio caches from the graph. The packed witness
producer is untrusted. The Lean checker tests its choices against the
actual graph and adoption bitmap, and the theorem
`Berstein.MemoReplay.checkGeometryCached_eq` proves that memoization cannot
alter the original exact comparison. Native acceptance of large files is
an execution result, not a theorem that reduces the whole file in the
kernel.

## Complete connecting segment

The five patched runs form a connected, already numerically known interval
`[4.373676788060, 4.468395306] ⊆ L ∩ M` (the Markov witnesses are ternary).
All their entrance, semantic atlas and successor checks ran on 4.32.2.
The same source plus `PatchedSpine.lean` proves the conditional joint
statements using only `propext`, `Classical.choice`, and `Quot.sound`.
Each row below is represented separately at the kernel boundary and in the
compiled check. Erasing a root bit and changing a word/tag were rejected.

| Source | Interval | Adopted rows | Geometries | Actual entrances |
| --- | --- | ---: | ---: | ---: |
| #46 | [4.373676788060, 4.37373] | 23,754,172 | 3,600 | 1 |
| #43 | [4.373729, 4.37719584] | 16,725,724 | 2,500 | 24 |
| #39/#42 | [4.377195839, 4.44537] | 4,644,327 | 676 | 49 + 3 |
| Seven-palindrome | [4.44537, 4.46467619] | 4,670,534 | 676 | 44 |
| Five-palindrome | [4.46467619, 4.468395306] | 3,485,816 | 484 | 7 |
| **Total** | | **53,280,573** | | |

This is not the complete 4.52 proof. The previously checked lower pieces can
join in the earlier conditional chain, but the #53 bulk guard could not yet
be rebuilt monolithically under the patched toolchain because of memory
pressure (SIGKILL, not a rejected real interval or row). The proposed
partition for that guard has not yet passed a full build. To connect beyond
the five-letter band, the pinned nine-letter/atomic/single-313 route remains.

The separate earlier single-313 table also accepted all 2,131,652 adopted
rows in 324 geometries and its semantic atlas passed (234 periodic
labels, 193 extension words). All 126 physical grafts covered the rational
span starting at 4.47213595499959; removing the floor atom was rejected.
This is not a new Lean proof of its interval:
the global guard and exact `√20` floor still need to enter the same
kernel theorem. Its native entries are 2/32-wide overlapping types, not
1/32 atoms; its check may not substitute the newer atomic type condition.

## Proof changes

- The ten marked centers +23 through +32 in #46 use the exact same
  220-node tree as the positive bulk guard. `checked_from_right_bulk`
  proves that every consulted window starts past the six-digit fixed
  right arm when its left depth is at most 16. The extracted trees,
  profiles and cap were not changed. The proof requires strict inequality
  for the first consulted index, not just that the marked center itself
  is past the arm.
- Eight large W13 near cases split into 30 small kernel proof modules.
  Each tree reuses the same frozen encoding. Decoding correctness and
  parent compositional lemmas connect the checked pieces to the original
  statement. This addresses peak memory, not a change in mathematical
  assumptions or a weaker checker.
- A shared formal spine consumes one acceptance statement per table.
  The compiler/data trust boundary is unchanged: the kernel proves the
  implication, and the runtime transcript and SHA-256 pins establish
  which concrete data were checked. No conclusion about the left
  endpoint's maximality follows from these inclusions.

## Distinct all-scale bridge

The exact ratio cuts are rational powers, rather than the rounded outer
enclosures stored in the certificate. `AnnulusExactCuts.lean` uses the
recorded exponent to attach the correct cuts to a physical row.
`AnnulusPhysicalEndpoints.lean` identifies the denominator's lower
label by `emptyIdx` (with the correct parity), then fuses the four
physical endpoint formulas with the exact ratio and requested knots.
The kernel verifies this generic implication; instantiation for all 19
seeds at every scale, and their global gluing, are still separate.
See [the remaining proof order](annulus-join.md).
