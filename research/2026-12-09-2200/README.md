# Dec 9, 22 JST: follow the points, then test nearby charts

Two independent verified outcomes are on main:
[five maximal gaps below 4.1](https://github.com/K-Yamada-2002/Berstein/blob/87e1017c969a43a625e5df732201a0522e0a6dcd/research/2026-12-09-gap-40806-five/README.md)
and [a gap-width bound for the entire target](https://github.com/K-Yamada-2002/Berstein/blob/083669d57547acfb40c0aeb1a02b257acd90ace1/research/2026-12-09-target-gap-width/README.md).
This draft records separate experiments that do **not** establish a
new interval or alter the registry.

- The left-frontier point net fits the existing marked prefixes
  `11133/12132`. Ranking cuts by how many of the actual finite padded
  point representatives they preserve (rather than how many abstract
  DFA transitions they preserve) suggested `1212121` and `12121`.
  Insertion into B19 makes multiple previous longer restrictions
  redundant. Do not confuse sampled survival with closure.
- **Short guard, same root.** Adding `1212121` yields an all-position
  cap `4.3733395475487631282684…` at `11133/12132`; adding `12121`
  gives `4.3718142370660658608015…`. The exact cap enclosures and
  their realization cases were validated by a separate BigInt
  implementation. For each cut a constructive point net fills all
  4,096 bins in the tested strip immediately below the old floor.
  The seven-digit cut also fills 4,096 bins across
  `[4.373340,4.373460]`. These are discrete padded-core points,
  independently checked with the net verifier; they do not fill an
  interval. Both direct atlases and the R7-mask lift prepare exact
  entrance bands but their provisional masks are not certificates.
- **Different root below the frontier.** Across `[4.3729,4.3732]`
  the center-prefix diagnostic for all 4,096 samples selected `11133/12133` (a different last digit
  on the right). The five-digit cut's separate all-position guard
  works at this root as well. That gives a concrete second chart to
  test independently rather than extending the original chart alone.
- **4.2 alternative entrances.** The most frequent sampled prefixes
  begin `13312/23331`, `13312/23332`, or `13312/23333`.
  Candidate bans `{131,323}` and `{131,313}` retain many of these
  representatives. With the original ratio grid, the asymmetric
  `13312/23333` entrance is outside the grid (near bin −166); a
  wider grid gives a valid exact physical entry. The first
  16-bit menu executable failed before searching; the 32-bit
  control reaches the real local coverage failures. The two
  tested depth-five atlases lose demanded root rows. See the stock
  replay receipts for which removals were independently confirmed.
- **Outer diagnostic.** The line-graph lift remembers actual edge
  histories. At a lifted edge, bounds can be recentered on a 3
  inside the remembered factor, not only on the newest digit.
  In a shallow-ban matched control this reduces some unresolved
  branches. With a starting ban radius of eight the chosen lift
  cap adds no useful deletion on the matched windows. Neither
  result is a new spectral exclusion. The rational polygon vertex
  bound tests a rival over the strip `a ≤ X+Y ≤ b`: one outward
  coordinate is composed with a forward prefix map and the other
  with an inverse prefix map of equal parity, so the rival height
  and its difference from the marked height are monotone along
  each edge (along a fixed total, compare a contraction with an
  inverse expansion). It showed no marginal gain on the deeper
  matched windows and is not a production rule.

For reproduction use the pinned prior line `0fc7653a7047d9705d6834bef257990d56b3776a`
and pre-run main `7c26e89fd3c04bce371b80e284f29a314ab532bb`.
The atlas, closed-band verifier, and split physical audit are from the
main sources. `prepare-atlas.sh` builds the current inputs using the
provided copies of the directed geometry generator, independent atlas
audit and entry program. Compile `scope-packed-index.cpp` from
`research/2026-12-08-1500` on the pinned prior branch with
`g++ -O3 -std=c++20 -DNDEBUG -pthread`. Apply `packed-deep.patch` to
switch to the actual wide-menu finder. For exact removals, append
`stock-removal-driver.inc` (with `#include <sstream>`) in place of
the stock independent closure checker's `main` and replay the
ordered row lists. The driver asks the unmodified `verify_cell`
method whether the requested row has a witness in the current
larger mask before removing it. A deleted required row is thus a
fixed-atlas obstruction, not an impossibility for all charts.

## Terminal results and continuation

| Search | Cells checked | Exit | Reached rows without selected witness |
|---|---:|---|---:|
| 1212121, freshly reanchored | 230,000 | cap | 513,172 |
| 12121, freshly reanchored | 210,000 | cap | 484,978 |
| 1212121, projected #48 atlas | 210,000 | cap | 419,029 |
| 12121, alternate 11133/12133 root | 110,000 | cap | 434,368 |
| {131,323}, 13312/23333 | 1 | required row lost | not applicable |
| {131,313}, 13312/23332 | 66 | required row lost | not applicable |

For the capped rows, neither a demanded row surviving nor the
existence of many local witnesses is closure. In the #48 transfer
control, both initial and projected masks are search data until every
adopted row is verified. The two 4.2 root losses were reproduced by
the stock checker with no unverified deletion: one immediate removal
in the first case and 108 successive removals in the second. Each
only rules out the selected demanded band in the selected atlas.
Do not repeat either without a change to the local cover rule,
entry geometry, or witness graph.

Inputs and target bands are in `fixed-controls.tsv`; the latest logs,
exact local guards/entries and pins are in `receipts/`. The
`seeds/` loss deltas can be applied with `apply-loss-seed.py`
after regenerating the exact graph and initial seed. They contain no
witness choices or trusted proof status. Full checkpoints are not
needed to reproduce the listed configurations.

The run started at 12:58:24 UTC and the bounded computations reached
their terminal checks around 13:18:44 UTC, roughly 20 minutes and
20 seconds elapsed before publication of the diagnostics. Finder
durations in the per-case receipts are measured wall times that
overlap, not additive CPU time. The independent full rerun of the net
ran separately from the chart searches; no time was added by waiting
just to meet a target duration. No new interval inclusion was claimed.
