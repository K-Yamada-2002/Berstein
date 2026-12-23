# Eventually periodic all-position checker (2026-12-20)

`AdaptivePeriodicTape.lean` extends the constant-padding checker to
independent positive periods `pL,pR` and phase functions on the two sides
of a finite tape `w`. At radius `r`, the finite check visits the patch strip
`[-r,|w|+r)`, omits the center, and checks exactly one full cycle on each
side. The number of rows is `|w|+2r+pL+pR-1`, with no common-period
expansion. `checkPeriodicTape_iff` proves equivalence to checking every
other integer position (with the same radius and cap) and validates the
periods and center. The reduction concerns the Boolean guard; it does not
claim the rational upper bound is necessary for center dominance.
The inequalities themselves still use the unrestricted ternary residual
enclosure. `periodicTape_markov_of_checks` combines successful checks and
a matching lower bound at the center into Markov spectrum membership.

The concrete R7 example uses left period 2 and right period 3 and yields
a Markov value in [4.37359157703839, 4.37359157703849]. For the broken
period-64 right pad, all 63 noncentral strip checks pass, but the
all-position verifier rejects phase 55. The kernel additionally proves
the value at 55 is at least 4.54 and exceeds the center value. The
test would pass if the verifier checked only near the central tape.

## An exact Hazel background witness

`AdaptiveHazelPeriodic.lean` uses the actual Hazel extremal words from
[the width-ratio construction](https://github.com/K-Yamada-2002/Berstein/blob/857ea739279d192a104aea959d513b6e2b941a7c/research/2026-12-20-width/README.md#3-無限降下と両スペクトル):
`11231323` and `1211231323`, read outward from the marked 3 and then both
continued by the period `1323`. At radius 24, all 74 noncentral checks
pass with cap 4.22; the lemma extends this to the actual local value at
every noncentral integer position, with a proved margin of at least
0.09 below the central value. The periodic equation and two
prefix Möbius maps are evaluated in Lean, giving exactly
$(13369-452\sqrt{10})/2769$ as the central value and proving its
membership in the classical Markov spectrum.

This checks one actual Hazel witness, not the extremality of these
words within the admissible language, the noncentral guard for all
Hazel realizations, their Lagrange padding, the partition/width-ratio
inequalities, or any of the accepted rows in the Hazel table. It is
not a formal interval extension and does not establish that the
background is an interior point. Those are separate consequences of
the existing numerical construction and still need formalization.

## Replay and trust

Run `bash verify-lean.sh <pinned-upstream> <package-cache> <lean>`
from this directory, as in the preceding pilot. The wrapper pins Lean
4.32.1, Mathlib and the Freiman upstream source revision and compiles
both modules. `audit-periodic-tape.py` independently builds continued
fraction matrices over the rationals; its output must match
`periodic-tape.json`. The concrete acceptances, rejection, algebraic
identification and membership are kernel theorems, not imported C++
receipt assumptions.
