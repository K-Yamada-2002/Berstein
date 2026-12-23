# A sparse Lagrange witness for the exact Hazel background

For the exact algebraic value B = (13369 − 452√10)/2769,
`AdaptiveHazelLagrange.lean` proves `hazel_background_mem_ternaryPerron`
and `hazel_background_mem_lagrange`. The existing
`hazel_background_mem_markov` identifies the same value in M. No statement
here makes B an interior point or verifies the Hazel interval table.

Use the four-periodic padding `3231` in a fixed phase, and insert the
19-digit Hazel word at positions s(0) = 0 and s(k+1) = s(k) + 68 + 4k.
The start of each insert is congruent to 0 modulo 4. A radius-24 window
can meet at most one insert. It agrees with a translate of the isolated
Hazel tape, or with a purely periodic phase when there is no insert.
At every sufficiently late position other than an insert's mark, the
finite-prefix error bound gives a one-sided height at most
4.22 + 2/4^12, strictly below B. At the marks, windows of growing
radius agree with the isolated mark, and their heights converge to B.
The ordinary one-sided Perron-to-classical theorem gives membership in L.

Replay using `verify-lean.sh <pinned-upstream> <cached-Lake-project> <lean>`.
It checks the pinned Lean v4.32.1 and Mathlib revisions, rebuilds the
local proof modules, and prints the axioms for both membership theorems.
The proof does not depend on the external fixed-width table or an
acceptance receipt. The separate `audit-hazel-sparse.py` uses exact
rational arithmetic as a regression check, not as an input to Lean.
It checks the radius-24 geometry and growing-radius examples and
distinguishes two mutations: altering the start phase and shrinking
the separation enough for a window to meet two patches.
