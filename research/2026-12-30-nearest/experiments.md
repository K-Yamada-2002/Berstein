# Nearest integer coding trials, 2026-12-30 UTC

Berstein `c12a2e2f9bdf10278f04c9ea1fc1db5cec7fbeb1`,
upstream `3d149dc34f94e67fee0bd2a9a51642a9ba8fd537` read-only.
Local Python 3.12.2, Apple clang 21.0.0 C++17, `-O3 -Wall -Wextra`.
Single search at a time using `python3 -BS`, with a synchronous
integer helper for the accelerated path. No external job.
In this file `d=research/2026-12-30-nearest` and `w=work/nearest`.
Disposable discovery scripts in `w` are not inputs to verification.
Numbers are observed user+system CPU seconds / CPU limit in
seconds, approximate. An internal cutoff, exhausted limit or
a failed proposal gives no upper bound. The [final replays](README.md)
replace every discovery step.

## Background and first search

* `$w/toss.py` at heights 4.1, 4.09999, 4.09 to depth 11 used
  floating point shortening on both ends (.03+.01/4). Switch
  to exact `initial`, `forced` through depths 2 to 9 and regular
  expansion with heights (.79+.02/6). Test depth 11 conflicts
  for orders 1 through 6 (.08+.01/5).
  The attempt to list all minimal ordinary absent words for
  `D E` hit the old length-13 assertion (.03+.01/5). The
  parity issue is resolved below. Try `D E`, `D A C`, `D A B`,
  `AD BD DD AE ED CD` and replace the last CD by DA (.03+.01/5).
* `$w/opt.py 1/1 2/2 3/4` to `trial` (3.61+.03/11),
  `4/12` to `tr4` (9.82+.03/16), `5/8 6/9` to `tr5`
  (17.02+.08/21, internal stops for the last pair).
  The second number is a search allowance. Initial comparisons
  used the regular graph and `poly.candidate` at .65, degree
  9, 32 steps. `$w/scale.py trial tr4` fitted roots with
  degree 15, 75 steps (.71+.02/12), component check .07+.01/6.
  Repeating on `tr5` cost 1.10+.02/8.
* Signed `operator_cf.prove` at degree 13, 108 steps around
  those centers with radius $2\cdot10^{-11}$ passed both tests
  only on the initial order-six candidate (2.51+.04/12).
  `$w/signedguess.py trial tr4 tr5` used degree 15, 130 damped
  steps (2.73+.02/10). At the revised centers degree 15 and
  142 steps proved both bounds to radius $10^{-13}$ for the
  six then-current models (2.46+.01/12). Freeze depth 13 for
  `forced` (.15+.01/8). It produces 3, 5, 10, 8, 27, 34, 40,
  50, 42, 67, 119, 98 exclusions by length from 2 to 13.

## More competitive exclusions

* `$w/seek.py 1 2 3 4 5` with signed degree 7, 31 damped steps,
  fallbacks 11 and 15, shortest clause then frequency, certified
  all five at the final centers (7.00+.04/41).
  `$w/seek.py 6` at .6505865640139 to `log6` stopped
  at 37.83+.19/38. `$w/pick.py 6 "$w/log6"` on partial
  output found .6506376452157 (2.36+.02/7). Check two
  choices (.28+.01/5). On all available output find
  .6506513692341 (3.15+.01/7). Another `seek.py 6` to
  `log62` stopped at 44.88+.14/45. `pick.py 6` on that
  output gave .6506993476627 (2.63+.01/7).
* `$w/seed.py 6` ordered by $|f'_w(1/3)|^{.6507}$, greedily
  bounding the cost of pending pairwise disjoint clauses. Use
  slack 1.12, 60,000 node limit and 140 candidate limit. After
  450 nodes and 114 candidates find .6507404183331 (2.95+.01/8).
  `seek.py 6` with widest minimum signed hull first closed in
  1,212 nodes with 304+13 successful bounds (13.52+.08/59).
* `$w/seed7.py 7` with initial bound 1, slack 1.04, 2,400 nodes
  and 26 trials gave .6508231451981 (2.80+.02/9). Stop
  `seek.py 7` to `log7` at 65.8+.23/66. `pick.py 7`
  first on four lines and then on the available log gave
  .6508264242548 and .6508298300321 (2.17+.02/7, 1.95+.01/7).
  `confirm.py 1` then `confirm.py` with the penultimate center
  passed (1.79+.03/4, 20.64+.14/37).
  A suffix matching improvement with the latter center to
  `log72` still stopped (95.72+.33/96).
  Probe 100 initial steps (about 4+.02/5). Direct, undamped
  iteration and splitting first by a member of the target set
  still reached the limit in `$w/time.py 7` to `log73`
  (74.77+.26/75). Inspect clauses (.26+.02/3) and their
  components at orders 6 to 8 (.25+.01/4). Approximate pressure
  scores on the mandatory graphs at orders 5 to 7, degree 9,
  54 steps (under .4/4), 7 to 12, degree 7, 42 steps
  (under .9/4), and 7, 8, 10, 12 at degree 9, 139 steps
  (1.95+.01/6). Profile 120 direct proposals (3.43+.02/6)
  and check normalized coefficients in degrees 7 and 10
  (.20+.01/4).

## Order seven

* A preliminary degree-10 helper used floating proposals and
  was superseded before verification. Use integer proposals
  and initially bound their magnitude by 8 (compile .37+.36/12).
  `$w/quick.py 6 7` with width order passed order six and
  stopped during seven (66.88+.62/67). With 416 clauses,
  410 variables, there are 40 binary clauses (.18+.01/5)
  and component sizes 256, 97, 3, 24, 30 (.18+.01/4).
  `$w/range.py` estimates degree 8, 85 steps, gave log
  growth .000326, .000189, .000158, .000145, .000142,
  .000140, .000139 using only the necessary exclusions
  through lengths 7 to 13 (2.60+.02/4).
* `$w/focus.py 3000` (4.26+.06/12) traced every thousandth
  node. `$w/focus.py 11000 double clip single` adds the
  mandatory length-eight exclusions to the upper shift,
  rejects impossible required words, and tries members with
  more binary clauses first. It stopped at 37.86+.21/38.
  Use instead the incoming degree bound of [test.cpp](test.cpp)
  (compile .54+.46/10). `focus.py 6000 double clip single`
  stopped at 29.83+.20/30 to `f2`. When the parent process
  was stopped the helper also reported EOF before its 0
  terminator, as expected. No such log is a certificate.
  Convert the first 34 unresolved leaves to ordinary graphs
  and compare their maximum heights (3.98+.03/6). Nine
  exceed the ceiling. `pick.py 7` on these gave .6508376136339
  (3.11+.01/6).
* `focus.py 17000 double clip single lite` suppressed higher
  degree fallback for discovery (34.23+.21/41, 261 unresolved
  among the first 17,000 nodes). `$w/tune.py "$w/f3"` on
  partial output stopped at 7.96+.04/8. A separate helper for
  approximate ordering compiled (.48+.47/5) but was unnecessary.
  `tune.py` on `f3` gave .6508482313826 with maximum near
  4.099990065327307 (24.03+.07/32), using the signed maximum
  and a degree-eight 49-step comparison. Freeze the new words.
  `focus.py 25000 double clip single lite` passed all 5,562
  nodes (8.55+.07/55, the final shell `grep -c unresolved`
  prints 0 and returns 1).

## Comparison to regular digits

Probe `a 1^j b` for $a,b$ in 2,3 and $1\le j\le12$
(.23+.01/3). `$w/minimal.py` computed pairs of final sets,
productive continuations and cycles of length at most three
(.32+.02/4). Found a two-step cycle for every case. The pairs
visited, by $n$, were 8, 24, 48, 75, 75, 117, 276.
`$w/lift.py` enumerated minimal exclusions through 22 and
tested truncations from 8 through the first successful length
up to 16 (1.05+.03/6).
`regular.py` before dimension tests started at 2 (1.08+.02/8).
`$w/measure.py` used degree 18 and 131 steps on the regular
upper shifts to propose centers (7.07+.06/18).

## Final checks

The commands are in [README.md](README.md). `confirm.py` uses
degree 15 and 142 signed steps, degree 31 and 214 ordinary
steps, all seven winners (21.85+.06/59). `regular.py` checks
the exact cycles, minimum truncation lengths, ceilings and
regular bounds at degree 31 and 214 steps (17.26+.05/50).
Accelerated `optimal.py` uses 36 integer iterations,
degree 10 (10.21+.09/25). An earlier nonaccelerated run
was interrupted by the CPU limit (114.65+.41/115).
The complete nonaccelerated replay at degree 10, 36 steps
took 112.36+.37/236. Every count by category agreed between
the two runs, using `10` for `normalized`. The witness digests
record different data on the two routes. Neither verification
calls the callback for unclassified shifts. The [stable
projection question](transfer.md) is still open.

A consistency pass comparing the two tables of fourteen rows with
the JSON data caught a one-unit last-place transcription error
in the fourth dimension center (.03+.01/7). After correction
the fourteen rows, the two totals and every branch count agreed
(.03+.00/7). As an additional check, build the helper with
`-O2 -fsanitize=undefined -fno-sanitize-recover=all` instead of
`-O3` (.47+.34/16) and rerun the accelerated command. The check
passed byte for byte, 10.58+.07/41.
