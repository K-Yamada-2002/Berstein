# Alternative sparse blockers on the old rooted physical problem

The base grammar and the concrete outward root 111321/121331 are
unchanged, except for one additional palindrome. Exact necessary-risk
enumeration at 4.373676788 found four potentially high radius-15
windows and 166 reversal-closed single blocker groups. Ranking by
actual independently checked transitions rather than word length
retains two alternatives: W13 = 2121311131212 and
W19 = 2312121311131212132. W13 contains W11 as a subword, and W19
contains W13: these are successively weaker language restrictions.
The number of disabled transitions need not be monotone for a coarse
suffix quotient, because its sets of possible concrete suffixes change.

Exact caps from the separate finite-window pass (and checked padding):

| Extra ban | proven rational upper bound, all other sites | padding pairs |
|---|---:|---:|
| W13 | 4.373637185009 | 1444 |
| W19 | 4.373676583425 | 2025 |

The exact-extrema routines give the respective algebraic upper bounds
near 4.373637185007986 and 4.373676583424687. For computation, the
independent finite rational bounds suffice and no equality is assumed.
Check this with verify-sparse-guard.py from the previous draft, passing
the rational upper bound, radius 15, the root, and extra word, then
--bulk-extrema. Bind five archived grafts to the W13 static chart and
old #44 bitmap; the exact physical band is
[4.373637185009,4.373676789] with 101 demanded atoms. Closure of the
new family is not asserted here.

The 80-state full W13 split remembers the entire additional forbidden
word suffix; each fine state keeps the base chart coordinates, all
admitted base bits are projected provisionally and legal moves are
checked on the exact product suffix. The current numerical priority
is testing that split with a fixed old seed, not revisiting the
already settled right endpoint. Wider proof is contingent on a full
independent accepted fixed-family audit and recorded trust boundary.
