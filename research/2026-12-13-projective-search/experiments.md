# Search record, 2026-12-13

Berstein base `efb51a929c03c71fae419a16aa1c85601997d61c`
([draft #78](https://github.com/K-Yamada-2002/Berstein/pull/78)).
The pinned upstream `3d149dc34f94e67fee0bd2a9a51642a9ba8fd537`
stayed read-only. Local bounded tests, no deployment or scheduled runs.
The [gap bounds](README.md) and the [bounded obstruction](grid.md)
have separate replays. Neither changes the interval registry.

## Accepted computations

From the repository root run

```sh
here=research/2026-12-13-projective-search
python3 -B "$here/discover.py" | diff -u "$here/routes.txt" -
python3 -B "$here/verify.py" | diff -u "$here/verification.json" -
```

Both comparisons passed. The first is optional. [discover.py](discover.py)
uses `step` and `hits` from the [fiber calculation](../2026-12-13-fiber-density/pressure.py)
with initial state $(3,-4,-4,-3)$ after `11 / 12` and total length at
most 20. It visits 4,057 nodes. The 189 selected pairs return to
the same state and preserve $J$ with sign $+1$. For two pairs
$(x,y),(u,v)$ form

$$
 x\,2111\,u\,(2111)^n\quad/\quad y\,1112\,v\,(1112)^n.
$$

For each of the 35,721 choices, compute a safe input interval from
the output interval and the proposed input angle box. Work downwards
in order of upper endpoint, retaining a connected chain and removing
redundant interior words. Aim for a ratio of 1.1 in intermediate
layers and 100 in the last backward layer. The first trial used
$n=8$ throughout. For $10^{14}$ the resulting first admissible
amplitude was about $7.8\cdot10^{-153}$. Using the successive values
$8,3,3,3,2$ backwards and dropping an unnecessary intermediate layer
gives $7.83\cdot10^{-112}$. The radius in the statement includes
the first factor 441 and uses the **upper** end of the covered input
interval. The proof separately verifies both the direct cover and
a version with relative slack $10^{-12}$ for [extra final
repetitions](limit.md#an-explicit-test-with-38-sequences).

An independent regression check, `python3 -B "$here/identities.py"`,
compares direct continued fraction evaluation with (6) on rational
tails. All 1,188 equalities passed, including 0, 1, 7 and 56 extra
repetitions. These finite substitutions test the formulas only.

The second command is the proof replay. Also ran with
`--levels work/cedar/levels`, an existing local copy of the
[moving-band table](../2026-12-13-moving-bands/verification.json).
The regenerated graph and table had the same SHA-256 values as in
that record. The verification of 6,105,675 rows, 379,767 splits
and 1,222 retries had zero failures. The graph settings are those
of [moving bands](../2026-12-13-moving-bands/experiments.md),
including 26 states, 155 negative ratio bins of pitch $509/500$,
two sub-bins, grid 64, depth four and spine ten. The verifier applies
[project.patch](project.patch) to the local projection copy. After
rechecking the graph, bounds, levels and last angular box, the commands
for the two window tests are

```sh
./packet graph.dat levels 100000000000 boxes 0 233624230669 267401227876
./packet graph.dat levels 100000000000000 boxes 0 236438980436 236441800436
```

Each output row lists sign, advancing runs, peak visits, minimum and
maximum level used, tree size and total visits. All four signed tests
completed. Wider pilot windows and higher divisors, including $10^{15}$,
did not produce a certificate here. A pilot with an out-of-range
integer constant was discarded. Only the bounded, checked arguments
in the two commands enter the proof.

The [grid replay](grid.md#replay) with `5 150` completed at pass 104.
The first version propagated orientation by parity. Repeating with
either choice of child sign, limited to 180 CPU seconds, produced
the identical [trace](grid/sweeps.txt) through zero. Only the latter
test is used. Its new grid differs from the earlier
[fixed-shape count](../2026-12-13-reachable-covers/atlas.md) in the
normalization, number of bins, cap and target coordinates.

## Optional floating-point screens

For exploratory reproducibility the two patches below recover the
floating screens, with guards around the conversion to a bin index.
They have no role in the two proofs. In a temporary directory, with
`grid` set to the absolute path of this record's `grid` directory, use

```sh
python3 -B "$grid/charts.py" --pilot > graph
patch -s -o pilot.cpp "$grid/sieve.cpp" < "$grid/pilot.patch"
patch -s -o slant.cpp pilot.cpp < "$grid/slant.patch"
c++ -O3 -std=c++17 pilot.cpp -o pilot
c++ -O3 -std=c++17 -DVARY pilot.cpp -o vary
c++ -O3 -std=c++17 slant.cpp -o slant
```

The pilot uses map scale 65536 and unrounded logistic cuts. The
arguments are bin count, log pitch, number of curvature slices,
target count, maximum total extension length, proposal cap, cap
multiplier and sweep limit. In the `slant` runs the final parameter
$\theta$ adds the choices $\pm\theta(p-p_{\rm mid})(1-|u|)$
to the unshifted knots. The first and seventh commands were also
replayed from the archived patches with identical output.

```sh
./pilot 48 .058 1 128 3 140 1.15 70 < graph
./pilot 48 .058 1 1024 3 140 1.15 68 < graph
./pilot 72 .039 2 256 3 140 1.10 70 < graph
./pilot 40 .070 1 256 4 268 1.05 75 < graph
./pilot 26 .098 1 512 5 1200 1.06 125 c5 < graph
(ulimit -t 43; ./pilot 26 .098 1 512 5 1200 1.06 140 c5b c5 < graph)
./slant 24 .11 1 128 3 140 1.06 100 1.05 < graph
./slant 20 .13 1 256 4 530 1.06 112 1.1 < graph
./slant 15 .168 1 256 5 1900 1.06 160 1.05 < graph
./vary 26 .098 1 512 5 2000 1.06 105 f5 < graph
```

| Run | Last sweep observed | Outcome of the screen |
|---|---:|---|
| 1 | 28 | empty |
| 2 | 68 | 12,988,576 remaining, unknown |
| 3 | 38 | empty |
| 4 | 45 | empty |
| 5 | 125 | 3,761,523 remaining, unchanged in the final cycles, unknown |
| 6 | 63 | 1,287,662 remaining at CPU limit, unknown |
| 7 | 38 | empty |
| 8 | 97 | empty |
| 9 | 139 | empty |
| 10 | 103 | empty |

Runs 1–5 cycle six parameter pairs. Run 6 resumes run 5 and varies
the choices, losing 11,220 cells in the first sweep alone. Runs 7–10
vary the choices from the start. Empty floating screens give no
mathematical exclusion. The exact grid uses rounded maps, caps and
cuts and checks every proposed deletion against the full menu.

## Open next test

For each of the 38 starting pairs, can one certify exact coverage
of the **same** window at all sufficiently late angles obtained by
appending `2111 / 1112`? The angular deviation tends to zero at the
same order as the physical displacement. The natural next Schecker
states can use the incoming angle and target together, allowing
longer steps only where the five-digit grid loses a cell. A table
asserting membership at finite error levels does not settle this.
