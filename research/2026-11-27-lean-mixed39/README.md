# Pilot Lean verification of the #39 physical root certificate

This research branch starts a Lean track without changing the numerical interval registry. It uses the actual 49 rows from the three-root construction, pinned by SHA-256 to #39.

- `Mixed39Chain.lean`, `Berstein.Mixed39.covers_target`: using the upstream `Berstein.FiniteCover.check_sound` verbatim, checks rational interval overlaps, root-family names, geometry/bin/type ranges, and the bit-offset formula. It concludes that every real number in [4.3775,4.44537] lies in one of the archived rational bands.
- `Mixed39Graft.lean`, `Berstein.Mixed39.computed_grafts_cover_target`: for every one of the 49 rows checks the rational continued-fraction folds, postfix-state/parity/remembered-suffix key, normalized denominator-shape containment, derivative-ratio comparisons and bounds at the two physical endpoints. It uses dyadic boxes deterministically extracted from the regenerated fixed graph; the real target is covered by the recomputed rational graft intervals.

All concrete acceptance theorems use kernel decision procedures, not `native_decide` or `lean --run` as a substitute for proof; the replay prints only standard `propext`, `Classical.choice`, and `Quot.sound` dependencies. No `sorry`. The generators only emit data/source, not assumed proof objects; input and regeneration are pinned and compared.

**Not yet formalized here:** that each extracted box bounds the analytic continued-fraction extrema; actual mask admission of each root row and the full successor-cover table; sound infinite descent and the all-position/limsup arguments establishing membership in L and M. The independently verified C++ result is unaffected. The next step is to reuse the pinned upstream graph, fractional-linear and prefix-shrink definitions rather than port the search engine. Export explicit successor-cover witnesses and connect their checker to the actual analytic definitions; generalize the old instance-specific forbidden-word gates instead of duplicating the common library.

## Reproduce

Use the pinned `verify-freiman-constant` checkout (see the repository’s upstream check), with Lean 4.32.1 and the pinned Mathlib manifest built. From the initialized `upstream/Lean` project, build `Berstein.FiniteCover` first. Then run from this repository:

```sh
bash research/2026-11-27-lean-mixed39/verify.sh
```

The script regenerates the graph and data in a temporary directory, byte-compares both checked Lean sources and invokes `lake env lean`. `LEAN_PROJECT_ROOT` and `LEAN_BIN_DIR` may point to an already prepared copy of the same pinned project and toolchain.

## Optional: one actual successor path

`bash research/2026-11-27-lean-mixed39/verify.sh --cell4` regenerates the pinned witness for geometry 0 / ratio bin −1 / elementary type 4 (physical root 1211/1211). The original upstream witness exporter is untrusted; Lean rechecks the five-node compact path's endpoint/overlap arithmetic and child ratio images and the selected atomic child-band unions using `GraphCertificate.checkPath` , `mappedBinsCheck`, and `FiniteCover.check` without changing upstream. `Berstein.Mixed39.Cell4.path_covers_of_deltas` applies the existing soundness theorems to get real successor coverage **conditional on the analytic delta and ratio enclosures**. Pass `--successor-cell` instead of `--cell4` to run the same arithmetic checks on all 27 adopted types of that cell, with the canonical list read from the pinned mask. Mask admission is checked against the pinned bytes during extraction rather than by these Lean theorems. No full mask or spectral membership theorem is claimed.
