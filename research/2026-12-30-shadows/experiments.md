# Vertical tests and replay

30 December 2026 UTC. Source `d56be805819d26723a04a2c14e92e23de85a5608`,
projective directory last touched by
`ad6ea257f4299a2ea3336c61b452e50c2903ddca`,
unchanged read-only submodule
`3d149dc34f94e67fee0bd2a9a51642a9ba8fd537`. Python 3.12.2,
short local standard-library runs. Times are approximate process
CPU in seconds, with a per-process cap after the slash.

## Reproduction

Run from the repository root with assertions.

```sh
set -eo pipefail
d=research/2026-12-30-shadows
(ulimit -t 6; /usr/bin/time -p python3 -BS "$d/prove.py" | diff -u "$d/result.json" -)
for f in audit local controls; do
  (ulimit -t 10; /usr/bin/time -p python3 -BS "$d/$f.py")
done
shasum -a 256 "$d"/*.txt
```

All passed (.34/6, .52/10, .01/10, .02/10). The SHA-256 values
for the two proposed chains are
`bffe03a5ff78fbcbe7d9510e140289c48d11b78c2cc03ceb8eb1deaeb421895c`
and `8a683a70d86f3ba46283285cda27d8a97080ac417cc61519e2c4d78d88846447`.
[prove.py](prove.py) pins both projective input files. Use the
[separate full replay](../2026-12-28-projective/README.md#reproduction)
for the recurrence itself, already run on those files. The present
commands recheck the use of that recurrence at the new entries.
The ordinary chains, the seven infinite families, the 32-digit
outer estimate and the separation constants passed. The second
calculation gave 55+2+50 open exclusion intervals and 294 positive
controls. It shares the proposed words and cells and reads the
seven templates as literal data from the syntax tree.
Seven defective inputs in [controls.py](controls.py) were rejected.
The half-turn and local restrictions have mathematical proofs with
[short arithmetic checks](local.py).

## How the candidate was found

The following scratch files under `work/clouds` were for discovery.
No search code or floating-point value is used as a certificate.
The typical invocation below uses `python3 -BS` under a CPU cap.
The fixed chain files replace the search in the replay.

* `gap.py` intersected exclusions up to denominator
  4, 7, 10, 16, 24, 32, 50 and 70, using 29 bisections in
  $[4,5.8]$ (1.47/13). `bands.py` and `sweep.py` tested initial
  blocks at 4.4844 and depths 3 through 7 (.14/5, .33/8).
  A trial on a separate 4.519448... pattern stopped with more
  than 160 prefixes at 13 (.35/6), undecided. `digits.py` at
  lengths 6 and 8 (.20/10), then lengths 8 and 9 in
  $[.48415,.48454]$ at caps 4.54 to 4.7 (3.19/14), hit the
  800,001 guard in the last sweep. The half-turn block was
  tested for three repetitions (.02/13).
* `greedy.py` followed the right ends of overlapping open intervals
  about $p/q+jb$ of radius $1/(Tq^2)$. An initial reversal of the
  convergent coefficients gave a zero denominator (.02/6).
  Corrected, at $b=.484385$ the sweep 4.53 to 4.55 (.12/7)
  gave a 31-link lower certificate at 4.546 with largest denominator
  315. `low.py` used 27 bisections from .4843822 to .484386
  (5.58/14), followed by 19 and 18 bisections around
  .4843829840097926 and .48438298420768916 with 93 links,
  denominator bit cap 53 (4.62 and 5.93/14). At
  .48438298420778916 the chain at 4.54707696679 used 75 links.
* `climb.py` maximized the cap for the current chain by linear
  inequalities in $b,1/T$, then inserted a new interval across
  each touching pair. After allowing contacts of the same color
  (.10/6, .13/6) 112 rounds (.93/10) reached
  4.54707696682842798... . Subsequent local probes used 12 to
  102 rounds and seeds just beyond the stops of the upper chains.
  Some starting chains exceeded the 150 or 420 link cap.
  The seed .48438298420832390317693956198 at 4.547076966919
  reached 4.547076966919883316840757615951342687649... after
  102 rounds (.76/8). This was a numerical lead only.
* For upper chains `trial.py` and `loop.py` ordered prefix pairs
  by the smaller denominator and used the projective entrance bands.
  After correcting an initial history test (.06/15), probes at
  4.55 took .05/15. Runs `loop.py T 0 .5` at 4.55, 4.5475,
  4.547077 and 4.547076967 (.38/11 to 1.08/15) gave 147,
  211, 290 and 391 proposals. Five narrower sweeps between
  .4842 and .4845, then .4843829842 and .484382985, each
  under .8/7, indicated the difficult region.
* `exact.py T lo hi depth rows` used rational outer estimates,
  using at most 6,500 visited nodes per entrance. A first
  run had a variable collision (.07/24). With that fixed, the
  following trials used $T=4.547076966$ plus the indicated
  decimal suffix by concatenation. Depth is the exponent in a
  minimum denominator cutoff $2^{\rm depth}$. Unless indicated,
  $[lo,hi]=[0,.5]$. Command and extraction for the final search

```sh
w=work/clouds
(ulimit -t 24; python3 -BS "$w/exact.py" 4.547076966919884 0 .5 80 1900 > "$w/e547076966919884")
sed -n '1,352p' "$w/e547076966919884"
sed -n '361,$p' "$w/e547076966919884"
```

| Suffix | Depth | Result | CPU / cap |
|---|---|---|---|
| 829 | 64 | local stop at 533 | 3.50/24 |
| 830 | 72 | stop at 712 | 3.99/29 |
| 84 | 75 | stop at 915 | 4.60/38 |
| 9 | 78 | stop at 1126 | 5.91/38 |
| 96 | 78 | covered in 404 | 1.68/38 |
| 93 | 76 | covered in 413 | 1.62/32 |
| 915 | 74 | local stop at 525 | 3.03/28 |
| 92 | 77 | covered in 445 | 1.75/32 |
| 918 | 80 | local stop at 617 | 3.70/22 |
| 919 | 80 | stop at 948 | 5.19/28 |
| 9195 | 80 | stop at 610 | 3.94/28 |
| 91989 | 80 | covered in 452 | 1.79/24 |
| 919884 | 80 | covered in 459 | 1.81/24 |

Local ranges were .484382984206 to .484382984210 or
.484382984208 to .484382984209. The last chain's lines 353
through 360 showed the repeats of digit 1. The central line
358 cost just above the proposed threshold. We replaced it
by the limiting point and promoted the other seven to templates.
No stop was interpreted as a negative result. On the new checker
the initial local variable `P` shadowed the word (.05/8).
The first suffix estimate used 4.5, which failed (.32/8)
for `11213`, where the bound is $656/145$. The proved cap
4.54 suffices. Preliminary full replay .37/8, second check .54/10.
The 32-digit argument uses a local radius. A trial extending the
34000 estimate over 86 dyadic bands up to a trivial height bound
left 19 cases open at depth 34 or the 1,000 pair cutoff (4.80/9).
There is no claim for that numerical constant globally.

The relation to the marked problem is [local](berstein.md).
The next question is whether an entry method preserving the
actual opposite past can give a comparable all-scales covering
near 4.1. This is open. No registry or figure change.
