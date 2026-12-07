# A shared Lean check for the #39 and #42 graph

The two releases use the same frozen graph, mask and successor closure.
The graph has 26 states and 676 geometries, and the mask selects
4,644,327 rows. It is enough to run the graph checker once; there are
two separate guarded-entry checks.

`common_sound` proves that one accepted graph together with the checks
of all 49 original #39 entrances and all three #42 entrances implies

```
[4.377195839, 4.44537] ⊆ M₃ ∩ L,
```

with the classical rational-approximation definition of L. The
rational lower bound is securely inside #43's interval and lies
slightly above #42's earlier exact algebraic lower bound. This Lean
check does not prove that earlier algebraic bound. In particular,
the #42 guard is for the actual fixed words and all positions; it uses
two directional finite bounds, not any global restriction across the mark.

Five #39 entrances have identical arms in one atlas state. At those
charts the true scale ratio equals exactly one, which is a boundary
between ratio bins. Treating the two occurrences as unrelated dyadic
intervals cannot prove the bin test. The new symmetric branch proves
the exact ratio from equality of the actual arm words and state
indices; it still checks the original cuts, language, all adopted
types, semantic atlas and the real physical coverage. The original
non-symmetric path is unchanged.

`six_releases_sound` composes this result with the previously
replayed #52/R7/W13 and the conditional #46/#43 theorems. It reaches
4.44537 on the right **conditional on all corresponding checks**;
it is not a completed Lean replay of that full connected range, nor
does it reach 4.52. No main, upstream or numerical registry edit.

## Reproduce

Start with the pinned #40 overlay and the
[#52 build](../../outward/README.md). Run
`verify-mixed-lean.sh BUILD_DIR [DATA_DIR]`. It builds the supporting
[#46](../r46/README.md) and [#43](../r43/README.md) sources before
the #39/#42 proof. The [axiom audit](axioms.txt) records the
kernel obligations.

Use the preparation steps of
`research/2026-11-27-mixed-floor/verify.sh` at the immutable #39
release (main snapshot 151f69e78305a7528d915d42071ff997962fb290).
Retain `generate-root.py` as `generate-selective.py`, and copy the
prepared `frozen.bin` to `adopted.bin`. Keep `base.dat`,
`candidate.dat` and `candidate.json`. The [three #42 roots](fixtures/graft-chain.json)
come from its published beta chain. Form the semantic atlas using
`fixtures/assemble-labels.py`, `fixtures/shape-tags.py` and
`fixtures/emit-sem-data.py` as in the #52 recipe. The atlas and all
inputs are bound by `graph-sha256.txt`. The root data and guard
trees are untrusted proposals checked independently by Lean.

The actual atlas, all 52 entrances and mutation controls passed in a
separate execution. All **4,644,327 adopted rows** over all 676 geometries
have now passed the independently accounted Lean replay. The receipt is
[replay/verification.json](replay/verification.json); the
whole-table checker is executed, not reduced entirely in the kernel.
