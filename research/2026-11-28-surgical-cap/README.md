# A ternary interval from 4√1302/33

Let γ = 4√1302/33 = 4.373725709737871…. We prove
**[γ, 4.37719584] ⊂ L₃ ∩ M₃**. The right endpoint strictly overlaps
the previously certified interval starting at β = 6√1495/53. Neither
γ nor β is claimed to be a boundary point of a spectrum. This is an
exact, independently replayable computational certificate, not a Lean
formalization.

## Removing the obstruction

The previous three forbidden words were 1313, 3131 and 21312. Add
only 311131213 and its reversal 312131113 to the two arm languages.
The new exclusion is the local configuration responsible for the
preceding background maximum; excluding the shorter subword 31213
would also lower that maximum but would remove additional continuations.
The narrower language change used here needs a fresh mask. In particular,
lifting a previous mask by matching suffixes was only a search heuristic:
old accepted bits did not count as new evidence.

The exact background maximum is γ. The maximizing inward-outward pair
has prefixes/periods `11131212/(1311131212)` and
`12121311/(1312121311)`. Its fractional tails equal 
−17/11 + 2√1302/33 and −16/11 + 2√1302/33; adding the central 3
gives γ. The separate priority-queue computation bounds all other
legal two-sided words by raw rational cylinders, then compares the
attained alternating extrema when the two tails separate. It is not
used to produce the fixed mask or the physical grafts.

## Recursive arithmetic and actual roots

The finite descendant proof uses the same elementary bands and
ratio-dependent successor unions as the
[atomic-floor certificate](../2026-11-26-atomic-floor/README.md).
The state records the live avoidance suffix, parity, and last two
digits. A separate rational checker verifies the finite transition
semantics, attained endpoints, shape transport and derivative boxes.
The independent closure checker derives certified successor paths
from the fixed mask, using both extreme endpoint transports and a
disjoint-set forest. It does not call the discovery program or trust
its cached witnesses.

At each actual pair of prefixes the normalized band is transported
to the real marked-height coordinate. The 24 guard-certified grafts
cover the entire rational interval [4.37372570, 4.37719584] in that
coordinate. The exact rational checks bind each graft to its legal
word, shape, scale-ratio bin, and adopted bits, and verify every
adjacent overlap. The field `guard_floor` in `chain.json` only names
the lower endpoint of this *arithmetic* chain; it is below the spectral
guard γ. The distinction is necessary at the algebraic endpoint.

## Markov maximum and Lagrange limit

For each exact graft, the [reversed-cut bound method](../2026-11-28-exact-mixed-cap/README.md)
independently checks forward and reversed interval invariants for the
infinite tails at every competing 3. For a competitor within the
fixed prefixes this is ordinary forward tail evaluation. For any
farther competitor, the inward arm begins along a reversed legal DFA
path, then reads the fixed centered word and exits to the other arm.
Combining all classes gives the same exact upper bound γ for all
24 grafts. Digits 1 and 2 cannot reach γ. A separate rational,
forward-only finite-window check reproduces the slightly weaker
cap 4.37372570974; it is not the justification for the endpoint γ.
For `t ≥ γ`, any realized marked height `t` is then the actual
Markov maximum, including equality at γ.

For Lagrange membership the prefix-suffix automaton checks one padding
route from each of its 23 live contexts into a nine-2 separator.
Only contexts `2131` and `312131` need the pad digit 1. All 529 ordered
pairs of contexts pass with the right-hand arm reflected, so the
padding introduces no forbidden word. Given a realizing two-sided
word, concatenate longer and longer centered blocks with these
separators to form a one-sided word. For fixed comparison radius,
unmarked windows lie in the background language once blocks are
long enough. Their local limits have height at most γ. Windows
at bounded distance from a mark converge to the corresponding
windows of the original word and have limiting height at most `t`.
The marked windows themselves have limiting height `t`. Uniform
convergence of continued-fraction cylinders therefore gives exactly
`t` as the Perron limsup.

## Replay

From a checkout with the unchanged pinned upstream submodule:

```sh
bash research/2026-11-28-surgical-cap/verify.sh
```

The script regenerates the graph, checks both SHA-256 pins, checks
the rational chain and both types of guards, and independently checks
all 2,500 geometries and 16,725,724 adopted rows. Use `--local-only`
only to check the graph semantics, guarded grafts, and padding; it
does not replay recursive closure. `AUDIT_JOBS` selects the number
of simultaneous audit slices. See `verification.json` for the exact
inputs and the independently checked slice totals. No discovery
reproduction is needed to verify the proof.
