# 2026-12-10 22 JST: new entrances from exact periodic points

Diagnostic continuation of #25, not an accepted interval certificate.
The verified left reach of the continuous interval through 4.52 is
unchanged. No new classical gap was isolated by these outer sweeps.
The separate global gap-width refinement is not inferred from the
inner or outer experiments below.

## Discovery, then a different exact replay

Instead of ranking only real-hull overlap, build finite periodic
witnesses with an exact period-matrix maximum. For a period (w),
the height at each rotation equals the square root of
`trace² − 4 det` divided by the lower-left entry of the rotated product;
a smallest such entry realizes the maximum. Compare against both bin
edges by squaring. The replay uses matrix conjugation rather than the
finder's prefix/suffix products, and checks a subsample of independent
dyadic continued-fraction enclosures.

Fully occupied nets of 20,000 strict bins of width 10^-10 were replayed
on width-2×10^-6 windows centered at 4.18, 4.198 and 4.2, and 17,000
strict bins on the same-width 4.1 window. At 4.18, 19,988 chosen
witnesses use outward prefixes `1331233/2222213`. At 4.198 the
dominant three choices all use `1112113` on one side and
`1133322`, `1133321`, or `1133311` on the other. At 4.2,
`13312/23333` accounts for 18,546 selected points, against 1,454
for `13312/23332`. At 4.1, 16,216 use the substantially different
entry `1211222/2111321`. These are frequencies of deterministic
witness selection, not spectral densities or maximality claims.
Independent wider nets and their local gap-size bounds are in
`broad-audit.jsonl` and `map-broad-audit.jsonl`.

## What the short languages do and do not fail to do

* For 4.18 and 4.2, the `{131,313}` marked construction has
  independently checked noncentral cap approximately 4.17605631748208.
  The `{131,323}` entrances near 4.198 have cap 4.19758124228303.
  The new 4.1 root under `{131,213,312,313}` has cap 4.07921561087423.
  Guard replay does not prove the central value has interval coverage.
* The 4.198 primary physical chart is admitted from the full seed,
  but its sole required row (geometry 291, ratio bin −116, type 11)
  fails immediately in an independent stock pass at width 120,
  including the depth-five version. Increasing the width to 240
  admits 36 predecessor losses before this row dies; the full
  37-loss sequence is independently certified for both 32 and 64
  bands. This is a fixed-atlas obstruction. For the disjoint
  `1133311` entry, a 64-band physical entrance survived the
  33,000-cell cap, but the proposed dependency table is not closed.
* Enlarging the move menu initially exhausted a 16-bit finder index,
  not a mathematical condition. The patch widens that index only.
  The width-120 depth-five 4.18 and 4.2 tests then ran through
  70,000 cells each without a closure. The wider 64-band 4.18
  version spent 33,000 cells and remained incomplete as well.
* Near 4.1, the best initial chain in the new short language lost its
  demand after 31,487 cell checks. Alternate physically audited roots
  supported nonempty partial graphs; two almost exhausted roots lost
  on restart. This is a finder observation unless accompanied by
  a complete independent stock-loss receipt. A cap or loss is not
  a determination that the target is not in the spectra.

## Whole-spectrum outer mesh

For the tested heights below 4.4, every possible marked maximum may
be studied with digits 1, 2 and 3; a 4 would force height at least 4.4,
and any maximizing mark must be 3. For each shard independently,
generate necessary forbidden words by an exact lower bound higher
than its ceiling. Use the actual entire marked word in both directions
to recover the allowed suffix state, then compute greedy lower/upper
tail envelopes in the trimmed automaton. Compare with unconditioned
and forbid-only controls. At caps all unresolved hulls are deposited.
An empty bin is exclusion; a positive count is an unclassified
outer approximation. The narrower `micro-ranges.tsv` tests,
derived from low-count windows, did not yield a zero.

The known #60 gap control is reproduced and all 29 excluded closed
bins checked by the independent, unconditioned symmetric rational
radius tree in `core.py`. `audit-mesh.py` checks emitted necessary
cuts one by one with exact fractions and independently enumerates
any purported empty bin. A false cut and a misassigned periodic
witness were both rejected.

## Reproduce

Use the pinned atlas and physical audit scripts from main
`083669d57547acfb40c0aeb1a02b257acd90ace1` and verify
`atlas-pins.txt`. Point the local `atlas` symlink at the
`research/2026-11-29-evening-palindrome/src` directory; point
`audit-split-physical.mjs` at
`research/2026-12-03-w13-closed/src/audit-split-physical.mjs`.
The separate `audit-split-flex.mjs` allows 64 bands without
otherwise changing the independent geometry calculation.

Compile `conditioned-mesh.cpp` and `periodic-net.cpp`
with `g++ -O3 -std=c++17`, adding `-lgmpxx -lgmp` for the second.
See `run-matrix.sh`, `nets.tsv`, `guard-runs.tsv` and
`chart-params.tsv` for inputs. Compile `scope-packed-index.cpp`
with `g++ -O3 -std=c++20 -pthread`; apply `scope-width.patch` for
the deeper menu. In a fresh directory, run `setup-chart.sh` on the
rows of `chart-params.tsv`, then `run-scopes.sh`. For a 64-band row,
set `GRID=64` and use the exact rational arguments with
`audit-split-flex.mjs` if the stock checker refuses the resolution.
Select, audit and test alternate physical entry rows using
`select-alternates.py` and `run-alternates.sh`. For independent
negative replay, replace the stock `audit-closure.cpp` main with
`stock-removal-driver.inc` and supply the ordered requests generated
by `loss-requests.py`. Check the loss, entry and guard separately.

The depth-five wider `1133311` control reached its 65,000-cell cap
without closure; the 129,555 unset dependencies are recorded as a
limit, not a rejection. The longer depth-four 4.18 and 4.2 jobs and
the complete stock replay for the 4.1 primary entry are recorded as
open at this snapshot, without treating their progress as a proof.
