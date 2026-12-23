# Afternoon round: 2026-12-23 JST

Research start: approximately 14:58:33; cloud checkout usable about 15:01.
Parallel mathematical and computational work continued through 15:57
and packaging/review followed. Exact worker CPU/wall counters are
in the respective logs; waiting, tool provisioning, and simultaneous
process time must not be added to obtain a single elapsed time.

## Verified results integrated in main

- #105 and #109: full independent verification of the short-background
  work, including new exact safe union hulls; no proof of H.
- #106, #107, #108 and #110: independently replayed extension from
  4.311899782449943136 to the inward 18-place lower bound
  4.311899782449943131 in both spectra, plus proximity <=1e-8 over
  the entire conjectured interval. The latter is not an interval
  inclusion. Full proof receipts in main, not duplicated here.
- Original 64 tests, both figure checks and pinned upstream checks
  passed for the integration. Upstream remains unchanged.

## Separate new methods in this draft

- [Mixed short backgrounds and projective coordinate](../2026-12-23-mixed-short/README.md):
  universal ternary thickness obstruction independently checked,
  exact projective 3-dimensional reformulation, existing closed Petal
  table lifted to validate the method, and a new finite candidate.
  No new complete low-background closed set.
- [Conditioned projection and shape states](../2026-12-23-wave-conditioned/README.md):
  exact old-table controls, narrower bin-conditioned projection,
  shape support invariance, additional shape-dependent rows,
  rigorous failure of specified fixed Hazel row with physically
  matched shapes and width ratio. No conclusion about the entire
  spectrum.
- [Incremental reverse dependencies](../2026-12-23-dependency-repair/README.md):
  old Bud root recovered from the entire candidate mask. Exact
  original verifier accepted 180,139 atoms, 0 failures.
- [New Hazel](../2026-12-23-hazel-short/README.md) and
  [CP26](../2026-12-23-cp26-stable/README.md): guards, exact physical
  root coordinates and candidate masks; no accepted new table.

## Parent exploratory timings

Fresh CP26 36 samples ended with 0.832068 fraction, 201.654 CPU seconds.
Three floating box sweeps ended at 0.811845, 800.273 CPU seconds in
the box phase; not fixed. Hazel's 36 samples ended at 0.873154,
479.515 CPU seconds; two floating box sweeps ended at 0.868767 and
466.8 CPU seconds in box phase; not fixed. Both were interrupted
and re-created using atomic checkpointing; all sample sweep fractions
and changed-row counts agree, but running times naturally differ.
The checkpointed samples took CP26 202.138 CPU seconds and Hazel
393.187 CPU seconds. The actual sample rows and deletion logs can
be saved and resumed, but are not proofs.

Initial new Hazel full-mask local extraction failed on row 13964,
after 39 row checks; subsequent restart/cached/batched trials were
capped or intentionally stopped to use stronger incremental repair.
Reverse dependency with point-by-point repair kept around 9 million
active atoms and over 380 thousand deletions before being replaced
with grouped bisection. The shape-aware grouped version ran 1,000
seconds, reaching 10,858,907 currently proven-but-not-closed atoms,
114,580 pending row demands, 417,694 new deletions and 269,660
invalidated proof blocks. It was capped, not closed. All deletion
logs are exploratory candidates; they do not prove nonexistence.

CP26's full-mask local trial reached about 6.49 million active
atoms, not closed, and was stopped in favor of the preserved
sample mask. The first seed extraction failed on row 64662 after
69 checks; exact incremental repair was subsequently run. Its
final status is in the final log summary.
