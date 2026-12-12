# Keeping the continuation by 1 after a nine-digit stem

**Computer-assisted inclusion.**
`[4.3507067942, 4.35373] ⊂ L₃ ∩ M₃`.
Both bounds are exact rationals. The upper bound overlaps the
[length-10 period-cut interval](../2026-12-12-adaptive-period10/README.md)
and improves the demonstrated left reach from 4.52 by about 0.003020016.
This is not a true endpoint claim.

## Selective restriction

Start with the nine bans of the length-10 period cut. Add
`1111131212` and its reversal `2121311111`. The existing
`1111131213` and its reversal cut the continuations by 3; the
new bans also remove the continuation by 2, while leaving a
continuation by 1. The resulting language is more permissive
than banning `111113121` and its reversal altogether. The latter
gave a low bulk guard but did not give a verified closed mask
under the tested stopping rules. That search is not an
impossibility result. All bans apply to each arm separately,
not across the marked 3. The ratio grid, 64 target atoms, 12-step
shape bounds, local ratio quartering and exact checker are
unchanged.

## Exact replay

```sh
python3 -B research/2026-12-12-adaptive-selective10/verify.py
```

The regenerated graph, exact input audit and the frozen half-mask
are then bound by hash. There are 96 states per arm. The
[unchanged verifier](../2026-12-12-adaptive-bins/verify.cpp)
accepts 71,670,397 stored rows over 9,216 geometries: 80,280
split rows and 62 fallback piece checks. The floating-point
search makes no proof premise. The four pieces of each split
parent cover the whole ratio bin, and every child lies in the
same fixed chart.

The [entry chain](chain.json) uses three physically verified marked
roots, `111211/121121`, `111211/12113`, and `12112/11122`.
The BigInt test verifies their actual closed bands and joins at
4.352609714946 and 4.351267404806. Descending through legal
covering cylinders gives the target height at the mark: at least
one arm grows at each step and bounded ratios force both arm
lengths to tend to infinity.

The exact Fraction and fixed-grid integer window checks at radius
18 bound all off-center heights by 4.3507067942. They verify all
marked roots and all windows in the unmarked language. As in the
first adaptive proof, take longer and longer marked blocks and
insert a legal pad and ten 2s between the two ends. The exact
check covers all 2,401 pairs of suffixes. In the limit, peaks at
the marks approach the target, and windows away from the marks
obey the unmarked guard. This gives the same Lagrange as Markov
value. The rational guard is not asserted to be sharp.
No Lean proof is asserted.

The same discovery parameters as for the length-12 and length-10
variants gave a fixed point after 43 sweeps at 71,748,614 rows,
then after eight directed repair sweeps at 71,670,397 rows.
The [receipt](verification.json) is from a fresh replay of the
frozen mask, both exact guard implementations and all three
physical entries.
