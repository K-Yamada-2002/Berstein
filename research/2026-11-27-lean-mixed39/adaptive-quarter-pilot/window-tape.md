# Finite tape: discharge all window positions in Lean

`AdaptiveWindowTape.lean` closes the quantifier left open in
`AdaptiveWindowMarkov` for a finite tape with the *same constant
background on both sides*. A word of length m, radius r and a
marked index cause the checker to evaluate m+2r slots (skip the
mark) and one constant slot. The border convention is precisely
`[-r,m+r)`. Outside that interval, integer inequalities imply
the center and every inspected digit are background digits.
`checkTape_iff_positions` is equivalence to the universal Boolean
check; it is not a completeness assertion for real spectral
membership. A lower check at the marked site and the ternary digit
proof finish actual membership in upstream's `markovSpectrum`.

The instance uses the literal R7 crossing regression from
`../lean-r7/R7CrossingWitness.lean`, translated by +18: the old
noncentral 3 at −18 is now at 0, and the protected central 3 is
at 18. The 24 literal digits sit in all 2s. Radius 20 verifies
all noncentral windows against 4.37 (and also the sharper 4.15), and the protected point is
in [4.37359635014343, 4.37359635014345]. The checker rejects when
the wrong mark (22) is excluded instead, or when the right tape
gets an appended 1312 whose middle 3 exceeds the cap. The Python
audit independently evaluates by continued-fraction matrices on
rational tail endpoints and checks both border cases and mutations.

This is an end-to-end **single Markov point** and a reusable
finite-tape soundness result. The same R7 setting already has a
separate guard pipeline. This does not prove that the adaptive
successor rows close, that arbitrary allowed infinite tails have
constant background, or that a new interval is in L or M.

Replay the usual `verify-lean.sh` with the pinned upstream and
Mathlib, then use Python 3.10+ (assertions enabled) in this directory:

```sh
python3 -B audit-window-tape.py | diff -u window-tape.json -
```
