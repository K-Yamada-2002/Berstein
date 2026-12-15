# Search and replay, 2026-12-15

Source Berstein `11059ae4bdcf97a397c9c4dfb558e353557ab26d` (#88).
Origin main at fetch was `9371d9efe35e464c959dea708b610be62da0c6a7`.
Upstream remains pinned at `3d149dc34f94e67fee0bd2a9a51642a9ba8fd537`.

## Exact closure attempt (UNKNOWN)

The [#88 commands](../2026-12-15-wide-step/experiments.md#zero-error-pilots)
give the 125-state `ridge.dat`, 16-part `ridge.cuts` and frozen prepass
`ridge.pre.tmp` with hash starting `fadc4b`. From the same scratch
directory, with `d` now pointing to this directory, the following
commands reproduce the complete checkpoints used here. CPU-capped
exploration requested more sweeps as recorded below.

```sh
./compact ridge.dat bridge.bin 1.018 155 16 0 8 .734 ridge.cuts ridge.pre.tmp >repair.log
python3 -B "$d/fast.py" compact.cpp >fast.cpp
c++ -std=c++17 -O3 fast.cpp -o fast
./fast ridge.dat ready 1.018 155 16 0 20 .745 ridge.cuts bridge.bin.tmp >fast.log
./reachable ridge.dat ridge.cuts bridge.bin.tmp 7290 -34 18 5000 local.bin
./reachable ridge.dat ridge.cuts ready.tmp 7290 -34 18 7500 local.bin
```

* The first pass requested 42 sweeps under a 120 CPU-second cap.
  Sweep 8 saved 119,058,960 bits, SHA-256
  `7bffae5dc0e58ee9b622ac9814bbe3979167f45a25224222f8e4bc2ec0035a88`.
  Sweep 9 still changed 78,682 cells. The traversal on sweep 8 first
  failed at geometry 294, bin −81, slice 13, atom 60 after 267 rows.
* The [exploratory variant](fast.py) uses two endpoint couplings in
  integer knot units and guesses the farthest target knot before
  checking overlap. It can choose a different subset and is used
  only for discovery. It requested 68 sweeps under 165 CPU seconds.
  Sweep 20 saved 117,424,487 bits, SHA-256
  `ff01df715d4dcf2d0584087b3a49a096abfdb57fe2c514f59fbb1095967c86c6`.
  Sweep 22 still changed 93,315 cells. The traversal on sweep 20
  stopped at geometry 126, bin −38, slice 10, atom 49 after 776 rows.
* Both search processes were interrupted at the CPU limit. Neither
  the timeouts nor traversal failures exclude another route or a
  closed family. No closure claim or interval follows from the counts.

The radius-30 ordinary and near-position guard at 4.343461952988399153
passes in exact rational arithmetic. The original 60-bit directed
grid could not decide the ordinary comparison. Changing only that
grid to 96 bits in a temporary copy passed independently, as recorded
by [corner.py](corner.py). The two-survivor test from the period-12
language was also too restrictive at radii 10, 11, 12, 14 and 16.
The [#88 sharp check](../2026-12-15-wide-step/ridge.py) groups survivors
by the first nine digits and remains applicable.

## Finite precision and endpoint gaps

The [main replay](README.md#replay) uses the #88 upper graph settings,
memory 2, depth 4, spine 10, grid 64, width 155, pitch 509/500,
shape steps 12, continuant balance 3/2, two ratio pieces, 56 levels.
The five-ban table SHA-256 is
`67ce6edcf94887df6fb9b47d099984186d8fbf7053388d29375354d440a424f7`.
The saved table can also be rechecked with

```sh
d=research/2026-12-15-bridge
python3 -B "$d/density.py" --table work/widestep/finite | diff -u "$d/density.json" -
```

The graph, levels and fixed verification were regenerated locally.
The final extra two shards and the widened exception window were
checked on the same table by hash. All six original projections and
the exception projection are in [density.json](density.json).

The search first used only `12211/11132` on [4.34344, 4.34393].
Trying to extend that projection toward the hull endpoints stalled
near 4.34309740970608 from below and 4.34469797157057 from above
in trials at distance 10⁻¹⁵. These frontiers are search diagnostics.
The separate first-difference proof found actual gaps of the chosen
sum set nearby. The exceptional entry alone stalled near
4.34309787715 when asked to continue to 4.343098. Returning to the
ordinary entry at 4.34309783 avoids that dependency.

**Next question.** Can a closed successor family use five-ban states
by default and allow the [checked repeated exceptions](README.md#repeated-exceptions)
at selected positions? The infinite argument now applies to this
specific rule. The unresolved tasks are to obtain closure and to
cover the physical entry. No repeated-exception hypothesis enters the
two distance bounds.
