# Search record

30 December 2026 UTC. Initial base
`54963a8bfd7e3f472ae58aefdf2c10865eb380cf`, finalized after the
independent [3132 threshold](../2026-12-30-3132/README.md)
`dd79481182fb6a8393864e7c16b77ae8c16f8587`.
Upstream `3d149dc34f94e67fee0bd2a9a51642a9ba8fd537` unchanged.
Local serial tests. Times below are CPU seconds with the cap after
the slash, sometimes given as a range for the parameter choices.
No remote jobs or table or figure changes.

## Exploration

The pilots in `work/overhang` used floats, approximate pasts and
some node budgets. No failure or timeout there is an exclusion.
Only the small checked calculation in this directory is needed to
reproduce the proof inputs. The scratch files are named here for
tracking the tested parameter ranges.

Use `clang++ -O3 -std=c++17 -Wall -Wextra NAME.cpp -o NAME` and
`python3 -BS`. Machine arguments below use the original order.
`one` bans `131` alone, `low` bans the five words in
[models.py](models.py), `nine` and `cp35` use the files indicated
there. `one1,low1` in `work/hinge` use one digit of memory beyond
the continuation class in `2026-12-20-width/chart.py`.

* `chart` (.54+.36/6). Pass `0 k 96 .5 .4 .08 2.5 .20 0` for
  $k=-1,1,2,3,4$ with lines `1 0`, `-1 0`, `.5 .1`, `-.65 -.12`
  (at most .02/9). With two more lines `.425 -.22`, `-.425 .22`
  test `i k 180 .5 .4 .05 2.5 .20 0` for $i=0,1$, $k=2,3$
  (at most .06/10), then `i -1 92 .528 .399 .065 2.5 .185 0`
  (.03/9 each). Test `i k 52 .515 .406 .075 3.3 .17 0` for
  $i=2,3$, $k=1,2$ (each below .01/12). The first low model at
  `1 0` had 185 words and 502 unfilled pieces, the third 407
  words and 12 unfilled pieces. These were restricted trials.
* Next use centered bilinear equations $pX+qY+gXY=z$ in the
  midpoint past coordinates, splitting the larger absolute
  coefficient. Test the number alive after a cut with an extra
  survival requirement on the full hull. `probe` (.51+.38/6)
  on both files, `1.03 5 .42 0 i 9 30000 17` for $i=3,5,7,10$
  with thresholds 1 to 10 and 12, 15, 18, 24, 30, 40, 50
  (.01 to .14/24). Then `1.03 5 .43 0 i 30 120000 17`,
  $4\le i\le10$ with thresholds 1 to 10 and 12 (up to .35/12).
* `sweep` (.61+.37/6, warning on missing return of a renamed
  main which was never called, later fixed). Both charts with
  `1.03 5 .43 4 11 i 8 2 50 17` for $i=3,4,5$ (up to 1.02/9).
  With `1.03 5 .43 n 20 3 8 2 30 17`, $n=3,4,5$, only `one1`
  at 5 completed with recorded output (8.51/12). The other five
  are incomplete. `stage` (.68+.12/6) used depth 4 then increments
  of two, the same arguments at $n=4,5$ (.046 to .366/5),
  also $n=6,7,8$ with cap 16 and required count 4 (.38 to 7.07/8).
  `samples` (.46+.07/6) checked individual lines on `one1`,
  including vertices 3 and 2 and vertices 1 and 2 at depths 4 to 10
  with `1.03 5 .43`. No claim is based on these samples.
* `roots` (.34+.22/6 failed on the name `ends`, .64+.19/6
  after renaming). Both files with `1.03 5 .43 4 12 3 8 2 30 17 i`
  for $i=1,2,3$ (.06 to .63/8), `one1` with
  `1.03 7 .44 i 14 j 8 2 20 17 2` for $2\le i\le5$, $j=2,3$
  (.005 to .156/10) and `1.03 5 .435 i 16 3 0 0 32 0 j`
  for $i=3,4,5$, $j=2,4$ (.34 to 4.01/6 except no output at 5,4).
* Generate the four files `NAME.in` by `equations.py NAME`
  with `Chart(words,128,256,"2.4",memory=1)` (.02 to .06/8)
  and check the 41 bans (.05/4). `grave` (.51+.39/9) used
  `NAME.in 127 90000 5 12000` (.16 to .19/6), then
  `NAME.in 1049 380000 11 50000` (.87 to 1.04/8) for all four.
  `phys` (.50+.33/9) used the latter arguments with one
  actual past from the all-2 loop per vertex (preparation .06+.01/4,
  runs 1.02 to 1.12/8).
* Inspect the cycles of lower and upper endpoints (.05+.01/4).
  Use `period.py NAME` to supply the graphs and all cycles
  (.02 to .06/3). `scanperiod 78 115000 5 14000` (.47+.37/8
  compile, .21 to .51/8 per graph), then
  `seeds 981 428000 9 51000` for cp35, nine, low (.48+.41/8
  compile, 2.37 to 2.59/12 per graph). `heads.py cp35 nine low`
  initially missed a variable (.07+.02/9), then corrected the
  previous-sibling update (.1, final 1.44+.03/9).
* `double.py cp35 4e-6 12` looked for endpoint returns with the
  same derivative modulo the contraction of a full cycle. Filter
  by the sum exceeding no earlier sibling, then try to isolate
  just the two orders, limiting visits to 350 (.14+.02/8).
  `double.py NAME 3e-7 15` found the three listed candidates for
  each of cp35, nine, low, none for one (.66 to 1.22/10).
  With the same arguments Hazel and `1313,3131,21312` gave
  no candidate (1.25+.04/10 and 3.11+.14/10). All these searches
  were bounded. Step inspections at depths 1 to 10 and periodic
  state inspection took .05+.01/5 and .05+.01/4. The exploratory
  input writers `equations.py,period.py` were kept in scratch.

## Verified inputs

Use [the replay commands](README.md#再現). `ties.py` initially
used a quotient digit graph. It was replaced with direct suffix
tracking, two-sided enclosures for each endpoint instead of just
the outer hull, and a check of all possible greedy splits allowed
by the error margins. The preexisting separation records agreed
exactly (.17+.01/8), followed by the greedy check (.17+.01/6).
Core, drift and switch checks took .18+.01/5 and .19+.01/6.
The two coordinate bounds and trace checks took .18+.01/6 and
.19+.01/5. The core sizes here count raw contexts. The earlier
memory-one chart indices 63, 14 and 7 for the anchors are no
longer needed. `moves.py` uses the two whole digit matrices for
each test of a move in [section 2](fine.md#2-effect-of-a-move-inside-a-string).
For $m=1,6$, $j=2,3,6,13$ and three choices of surroundings
it checks the sign and the ratio relative to $2e\rho^j$, within
.1 percent, for all three rows (.10+.02/6). This sample concerns
the factor $D_\sigma$ only. The asymptotic estimate, the effect
of $G$ and the uniformity in $j$ are proved in the text.

The unresolved issue is whether any one of the original charts
has a positive stable radius at a large $m$, equivalently (H)
for that graph. The counts cannot certify a closed table.
The test of all left-extendable contexts took .02+.01/6. Including
that comparison in the replay gave .19+.01/6 for the exact file
comparison and .10+.00/6 for the 72 finite move checks.
