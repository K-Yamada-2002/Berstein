# Calculations

28 December 2026 UTC, commits as in [the statement](README.md).
Python 3.12.2, local runs from the repository root.

## Discovery

`python3 -BS work/odd-periods/study.py` tried the odd $r$ from 1
to 21 with 105 digits of decimal precision. It computed the two
departures by direct matrix products and also by the cross ratios
in [the proof](odd.md), comparing to $10^{-100}$. CPU .01 second,
limit 6. The trial $r=1$ falls below 4.1 and is excluded. The
observed ratios $(E-b)/(c-b)^2$ and $(R-b)/(c-b)^2$ approached
.0869449427 and .0873287519, respectively.

Further inline Python trials used the same matrix routines. For
$r=3,5,\ldots,15$ compute $F_{213}(-P_X-z+x)$ and expand to the
first digit larger than 3 or 20 places. The first seven digits
suggested looking at the gap after `331212`. With
`PYTHONPATH=work/bands` the exploratory code in `new.py` tried
thresholds 4.1193, 4.12133, 4.1255, 12 initial 2s and prefixes
`331213,3312131,33122,3313` with length 200 beyond the
prescribed prefix up to its last digit and periodic context 42.
This suggested the tail $Z$. Checked the four coefficients at
$r=3,5,7,11,21$ and the inverse maps on first-digit images.
The even-period trial used $r=0,2,4,6,8$ and $s=0,2,4,6,12,60$.
These exploratory commands each took at most .03 CPU seconds
with limits 6 or 9. The extra insertion and 729 six-letter
comparisons were tested with `PYTHONPATH=research/2026-12-28-crossings`
and the functions `span` and `cap`, .04 CPU seconds with limit 9.

## Checked inputs and examples

```sh
set -eo pipefail
d=research/2026-12-28-odd-periods
r=research/2026-12-28-crossings
python3 -BS "$d/constants.py" | diff -u "$d/constants.txt" -
python3 -BS "$d/samples.py" | diff -u "$d/samples.txt" -
python3 -BS "$r/cuts.py" | diff -u "$r/cuts.json" -
```

All three matched, taking .05, .33 and .05 CPU seconds respectively
(limit 15). The first pass of `constants.py` took .05 seconds
(limit 10). The proof uses [the rational tests](constants.py)
and their bounds, with square roots first bracketed to $10^{-120}$.

The [finite examples](samples.py) evaluate both arms at every
matched 3 directly by outward rounding with denominator $10^{245}$
using at least 620 digits in periodic exteriors. They also compare
with a fixed-point expression at that grid precision as a consistency
test. The direct checks give unique maximizing indices for $m\ge3$
and the two orientations of the length construction in the even
example have both peaks strictly lowered. Parameters $r=3,5,7,11,15$
with $2\le m\le12$, and $r,s\in\{2,4,8,16\}$, 71 cases.
The initial examples script failed its index assertion in the
even case (.23 CPU seconds, limit 15). It had dropped the last
three digits of the finite period starting at the second 3,
although the next repeated 3 lies **outside** that period.
Using the first $n-2$ digits before the replacement, in agreement
with the first-mismatch formula, fixed the issue (.33 seconds).
The [example values](samples.txt) are truncated. No numerical
extrapolation enters the infinite statements.

The two families show sharp orders of the general estimates.
The question still open here is whether the same heights admit
different, nonperiodic representations in the support of variation
without the specified matches.
