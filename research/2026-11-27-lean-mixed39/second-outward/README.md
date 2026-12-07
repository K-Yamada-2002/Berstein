# Exact #53 guard and a reusable growing splice

This draft formalizes the *acceptance implication* for the published
#53 interval, not a new numerical result. `SecondGuard.peak_exact`
identifies its lower bound as

```
64728629392541447267/29600418085663838287
  - 2√10/21465132766978853 + 6√252590/1379
  = 4.3734766173549999126075…
```

`SecondGuard.both_sound` proves that an accepted certificate implies
every value from this exact bound through 4.37347684 lies in the
ternary Markov spectrum and the classical Lagrange spectrum.
`four_releases_sound` glues #53, #52, R7 and W13 **assuming their
acceptance propositions**, reaching 4.373676789 on the right. It
does not formalize the whole interval containing 4.52.

- Two directed bulk and 48 near-position cases are checked in the
  kernel. The bulk exception uses the two exact periodic labels, and
  the inward first disagreement is forced **before** the marked digit
  by `33` or `23121`. The rational-box mutation at the exceptional
  window is rejected in either direction.
- The reusable growing-splice proof now accepts any verified pad rule
  and real-valued height cap, not just the old fixed pad or a rational
  cap. The #53 instantiation checks the 53 suffix contexts; the
  all-twos pad is rejected for a newly relevant context.
- Lean execution accepted the exact physical entrance, all 110 ratio
  caches and the semantic atlas (604 labels). Reading the same bytes
  with the root bit cleared, a changed extension, or a bad tag fails.
  See [actual entrance log](actual-entrance.log).

All **7,130,815 adopted rows** of the immutable table passed the Lean
checker over all 12,100 geometries. The [whole-table receipt](replay/verification.json)
independently reconciles each disjoint range with the pinned bitmap.
Together with the already accepted #52, R7 and W13 data, this
verifies the range through 4.373676789 from the exact #53 bound.
No newer left extension follows from this. Even a whole
replay is a Lean execution, not kernel reduction of each row. See the
[axiom list](axioms.txt) for the mathematical theorems. Main and the
pinned upstream are unchanged.

## Reproduction

Use the rebuilt [#52 modules](../outward/README.md) and the same
pinned #40 Lean/Mathlib overlay. Run `verify-second-lean.sh BUILD_DIR`;
it generates the small guard modules from the saved proposals and
compares their exact fingerprints before compiling them. The parser
and numerical certificate proposers are not proof assumptions.

To reproduce the actual inputs, extract the immutable release
`e48b95da0aaa061801d6febb2071b4edb2794bb2` (including its predecessor
research directories), run
`research/2026-12-06-r7-second-outward/verify.sh --local-only` with
`AUDIT_WORKDIR=DATA_DIR`, and copy its `entry.json` plus the pinned
`generate-selective.py` into the data directory. Then:

```sh
python3 fixtures/assemble-labels.py DATA_DIR > DATA_DIR/periodic-labels.json
python3 fixtures/shape-tags.py DATA_DIR
python3 fixtures/emit-sem-data.py DATA_DIR > DATA_DIR/atlas.dat
python3 fixtures/emit-second-root.py DATA_DIR > /tmp/OutwardSecondRootData.lean
cmp OutwardSecondRootData.lean /tmp/OutwardSecondRootData.lean
bash verify-second-lean.sh BUILD_DIR DATA_DIR
bash replay/verify-second-full.sh DATA_DIR OUTPUT_DIR
```

The last command runs the non-kernel table replay, with exact
independent range accounting. Retain `OUTPUT_DIR` to resume.
