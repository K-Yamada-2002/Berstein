# Four state-aware path bans as six ordinary words and a small finite guard

2026-12-25 JST. Independent simplification of the conditional
[rank-free height theorem](../2026-12-25-unranked-four-guard/README.md).
The four monitored paths used in #127 can equivalently be expressed
using six extra **ordinary digit words** on the outward arms after the
entry 111111 / 1231:

```
3211213112313
3211312112313
23132113121123
33132113121123
231321121311231
331321121311231
```

For intuition, the state 17 contexts synchronize on suffix 32 and
state 32 on 231 or 331. Prepending the synchronizing suffix to the
corresponding monitored word gives precisely these six candidates.
The checker does not assume synchronization: it regenerates the two
machines and verifies equal labeled transitions on the entire rooted
reachable product. The ordinary digit chart has **63 ordinary states
and 158 edges**, rather than 687 marked-history states; the reachable
product has 402 pairs and 1,058 transitions. Thus, on these literal
rooted arms, the two continuation languages are exactly equal by
induction on finite continuation length. No condition is imposed on
digit sequences not reached from the two actual roots.

This identifies the same relaxed maximum B* from #136. The epoch of
a rank table and the choices by which a target is realized are not
part of this equivalence: proving closure still requires the actual
rank and local substitutions from #127.

## Radius-35 finite height certificates

For the original eleven plus the six words above, use the rational cap
4.31180159050316831821968748, slightly above the exact B* and strictly
below the proposed lower endpoint. The included manifest comprises
one bulk tree and 35 near-marker cases on each side: **71 cases,
16,784 nodes, 11,213 leaves**, depth at most 35 on each arm.

A leaf either contains a forbidden digit word (on an outward arm), is
inconsistent with the marked central 3 and the two fixed root words,
or has rational upper height at most the cap. In a window that
contains the central marker, read the left subword in reverse and
the right subword forward and apply the respective outward-language
constraints. Windows entirely on a single arm are handled by the
bulk tree, up to reflection. A split extends either the left or
right tail by every digit 1, 2, 3. This covers all legal completions,
including finite windows meeting the central block. The untrusted
generator uses recursive rational reciprocal bounds; the independent
checker evaluates the two remote-tail endpoints 1/4 and 4/5 by
unimodular continued-fraction matrices and respects parity. All 71
trees passed. False bulk leaf, missing near case, extra trailing
token, and a cap below B* are rejected. Digits 1 and 2 have height
below 4 and need no tree.

The finite-guard proof makes the splice particularly simple.
All 63 ordinary states admit a legal word of length at most four to
the state whose 2-transition is a self-loop. Thus any sufficiently
long prefix of a realized arm may be padded safely into all 2; special
rank-conditioned cutting points are no longer needed for the
Lagrange construction once the literal-language avoidance is known.
Use increasingly long left/right copies and increasingly long all-2
separators of length at least 71. A radius-35 window that does not
meet a marked central digit can be read outward along one padded
arm, or in reverse (or entirely in the separator). It cannot meet two
copied arms on opposite sides of a separator. Otherwise it is
covered by the corresponding near-marker tree (two distinct marked
digits are separated by more than 70). Because the checker bounds
the whole finite window with **arbitrary** remote tails in [1/4,4/5],
these noncentral bounds apply also to the spliced infinite sequence.
At marked digits the actual target height is obtained in the limit;
the uniform strict cap ensures the desired Lagrange limsup.

This is a conditional guard and concatenation lemma. It is useful in
Lean because a finite forbidden-word list and small tree manifest
replace all ranked height-graph semantics. It neither creates the
four-word-avoiding arms nor proves their existence for an interval.
The arithmetic and substitutions that produce them remain separate.

## Reproduction

    python3 -BS research/2026-12-25-digit-four-guard/equivalence.py | diff -u research/2026-12-25-digit-four-guard/equivalence.json -
    python3 -BS research/2026-12-25-digit-four-guard/check.py | diff -u research/2026-12-25-digit-four-guard/independent.json -

Both checks use the Python standard library; the first regenerates
the fixed chart using the earlier chart code. To regenerate the
untrusted tree file, run the included generator with radius 35, then
verify the result independently. No rank receipts are read.
