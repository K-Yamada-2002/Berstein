# Cut the old √20 background with one palindrome

This proves exact background maxima and strict all-position ceilings
for one fixed defect. **It does not extend an interval.**

Start with the ternary shift forbidding 313. Its exact bulk maximum
is √20, achieved by the 3121 orbit. The following three trials
each add just one palindrome cut from that orbit. The background
entries are attained exact maxima expressed as continued fractions;
the defect entries are safe rational upper bounds for every position
other than the marked 3 of the root 1221 / 3 / 1332.

| Added palindrome | Background maximum, rounded | Noncentral ceiling at 1221 / 3 / 1332 |
|---|---:|---:|
| 1213121 | 4.445369888113743979… | 4.445370000000000 |
| 312131213 | 4.468395301506831016… | 4.468395306000000 |
| 12131213121 | 4.471969231270099869… | 4.471969232000000 |

For a row with tails u / p and v / q in the next table, the exact
maximum is 3 + [0;u,overline(p)] + [0;v,overline(q)].
The slash separates a finite prefix from a repeated period.
Read both tails outward from the center.

| Added palindrome | Left tail prefix / period | Right tail prefix / period |
|---|---|---|
| 1213121 | 1213122312 / 13122312 | 1223121312 / 23121312 |
| 312131213 | 121312121312 / 1312121312 | 121213121312 / 1213121312 |
| 12131213121 | 12131223121312 / 131223121312 | 12131223121312 / 131223121312 |

## Why the shorter palindrome matters

Bounding the left and right maxima separately can miss a shared
forbidden word. In the first trial, the two individually largest
tails both start 121, but that pair gives 1213121 across the
marked 3 and is forbidden in the background. Keep both arms
of a finite window and test the joint bans before maximizing.
The deterministic first-difference order of continued fractions
then gives the greedy extreme at each terminal collar. The
denominator-product recurrence and rational interval brackets
separate all other centered collars; the independent verifier
checks improving first differences individually, through a
complete periodic suffix cycle.

The displayed tails obey both prohibitions including across the
center, and realize the maximum. The two eventually periodic tails
may be truncated and capped by all 2s. None of these bans starts
or ends with 2 or contains 22, so concatenating longer and longer
capped copies preserves legality. Periodic maxima approach the
displayed maximum. Thus the values lie in L₃ and M₃. This is not
an exclusion in the unrestricted spectrum.

## The exceptional fixed core

For 1221 / 3 / 1332, impose the bans on the two outward arms
only on occurrences that meet the variable continuation.
The whole fixed center need not itself be legal. Far enough
from it, a finite window is contained in a legal arm. Nearby,
enumerate only possible inward prefixes and put the actual
fixed core in the bound. The Python routine prunes using
one-arm greedy rational bounds; the independent Node routine
does a different split of the raw rational cylinders, with no
greedy assumption. Positions of digit 1 or 2 are at most 3.6.
The same finite checks hold in the approximating periodic words:
longer legal collars keep the actual fixed core and the 22
separators from occurring in the same checked window. Therefore
a marked height above the noncentral ceiling is an L₃∩M₃ value
if its legal tails are constructed.

## Reproduction

    node bulk-audit.mjs
    python3 -B bulk-extrema.py 313,1213121
    python3 -B bulk-extrema.py 313,312131213
    python3 -B bulk-extrema.py 313,12131213121
    node guard-audit.mjs 313,1213121 1221 1332 12 4445370000000000
    node guard-audit.mjs 313,312131213 1221 1332 14 4468395306000000
    node guard-audit.mjs 313,12131213121 1221 1332 16 4471969232000000

The last arguments in the Node all-position checks are integer
numerators over 10¹⁵. A guard reduces the noncentral cap but
does not prove closure of a candidate covering table. No interval
registry, figure, upstream or Lean change.
