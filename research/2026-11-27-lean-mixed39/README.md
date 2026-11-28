# Pilot Lean verification of the #39 physical root certificate

This research branch starts a Lean track without changing the numerical interval registry. It uses the actual 49 rows from the three-root construction, pinned by SHA-256 to #39.

- `Mixed39Chain.lean`, `Berstein.Mixed39.covers_target`: using the upstream `Berstein.FiniteCover.check_sound` verbatim, checks rational interval overlaps, root-family names, geometry/bin/type ranges, and the bit-offset formula. It concludes that every real number in [4.3775,4.44537] lies in one of the archived rational bands.
- `Mixed39Graft.lean`, `Berstein.Mixed39.computed_grafts_cover_target`: for every one of the 49 rows checks the rational continued-fraction folds, postfix-state/parity/remembered-suffix key, normalized denominator-shape containment, derivative-ratio comparisons and bounds at the two physical endpoints. It uses dyadic boxes deterministically extracted from the regenerated fixed graph; the real target is covered by the recomputed rational graft intervals.

All concrete acceptance theorems use kernel decision procedures, not `native_decide` or `lean --run` as a substitute for proof; the replay prints only standard `propext`, `Classical.choice`, and `Quot.sound` dependencies. No `sorry`. The generators only emit data/source, not assumed proof objects; input and regeneration are pinned and compared.

The root arithmetic is only one part of the proof. See the semantic replay below for the derivative, shape and spectral implications, and what still separates those from the full interval theorem.

## Reproduce

Use the pinned `verify-freiman-constant` checkout (see the repository’s upstream check), with Lean 4.32.1 and the pinned Mathlib manifest built. From the initialized `upstream/Lean` project, build `Berstein.FiniteCover` first. Then run from this repository:

```sh
bash research/2026-11-27-lean-mixed39/verify.sh
```

The script regenerates the graph and data in a temporary directory, byte-compares both checked Lean sources and invokes `lake env lean`. `LEAN_PROJECT_ROOT` and `LEAN_BIN_DIR` may point to an already prepared copy of the same pinned project and toolchain.

## Optional: one actual successor path

`bash research/2026-11-27-lean-mixed39/verify.sh --cell4` regenerates the pinned witness for geometry 0 / ratio bin −1 / elementary type 4 (physical root 1211/1211). The original upstream witness exporter is untrusted; Lean rechecks the five-node compact path's endpoint/overlap arithmetic and child ratio images and the selected atomic child-band unions using `GraphCertificate.checkPath` , `mappedBinsCheck`, and `FiniteCover.check` without changing upstream. `Berstein.Mixed39.Cell4.path_covers_of_deltas` applies the existing soundness theorems to get real successor coverage **conditional on the analytic delta and ratio enclosures**. Pass `--successor-cell` instead of `--cell4` to run the same arithmetic checks on all 27 adopted types of that cell, with the canonical list read from the pinned mask. Mask admission is checked against the pinned bytes during extraction rather than by these Lean theorems. No full mask or spectral membership theorem is claimed.

## Semantic replay (November 28)

```sh
bash research/2026-11-27-lean-mixed39/verify-semantic.sh
# Same proof bodies with a temporary smaller upstream import graph:
bash research/2026-11-27-lean-mixed39/verify-semantic.sh --narrow-imports
```

The replay first checks the source, Mathlib and toolchain pins, regenerates
the actual V1 DAT, independently decodes its 286 nonzero-tag side rows, and
byte-compares the emitted Lean table. The Python decoding and the raw DAT
identity are outside Lean. The emitted rows, finite rational boxes,
and associated mathematical implications are checked by Lean's kernel.
No `native_decide`, trusted executable, or new axioms are used in these
theorems. The two corruption controls reject a wrong periodic anchor and a
wrong derivative upper bound.

- **Tagged successors:** `Mixed39TagActual` proves transport of the actual
  infinite continued-fraction anchors and equality of the relative scales
  for any two decoded rows with the same nonzero tag. The period-trace
  argument shortens the three nonsyntactic classes; it needs no numerical
  approximations. `Mixed39TagBounds` checks all 286 dyadic derivative boxes
  and connects the verified factors to upstream `mappedBinsCheck_cover`
  when the graph transition is bound to those fields.
- **Shape and untagged successors:** 49 physical graft pairs start in the
  fine Q51 shape boxes, and 70 one-digit transitions preserve them along
  every certified path via upstream `shape_transport`. The 12 distinct
  periodic anchors are enclosed by 26-digit folds. All 6,176 untagged
  derivative boxes in the unchanged Q48 DAT pass kernel checks against
  those finer inputs. The proof reuses upstream `scale_append_ratio` and
  `square_fractional_enclosure`; each generated state's `actual` theorem
  gives a real relative-scale bound conditional on the current prefix
  lying in its shape box. The extractor independently binds those inputs
  to the pinned DAT and archive, and checks the known 47 failures of
  coarse-input interval propagation. This is not an admission or
  successor-cover check.
- **Attained raw endpoints:** `Berstein.Mixed39.Raw.both_attained` constructs two actual
  legal ternary infinite streams for any consistent physical prefix.
  Consistency holds at the 49 grafts and is invariant along the
  70 digit moves. The 398 rational CF label bounds and 676 deduplicated
  endpoint-transport and order records are kernel-checked. The external
  extractor matches these to the 8,256 raw IDs and all 6,462 legal moves
  from the pinned DAT. The Lean transport theorem is an identity of full
  streams proved from an 18-digit test, not a numerical proximity claim.
  Attainment suffices for the planned reuse of the older cylinder hull;
  this does not assert that the chosen endpoints are global extrema.
- **From a realized arm pair to the spectra:** The guard proves every
  noncentral height is at most 1751/400. The splice checks the 14,161 short
  padding seams and proves that these checks imply legality of every
  actual mark-free window. `Berstein.Mixed39.spectral_mem_of_realization`
  derives membership in upstream `markovSpectrum` and constructs an actual
  one-sided ternary stream with Perron limsup equal to the same point.
  The equivalence of this one-sided formulation with the classical
  Diophantine-approximation definition of L is not formalized here.
- **Current boundary:** The real cover by five successors is proved
  for one physical root and one elementary type, in
  `Mixed39Cell4Actual`. The growth and compactness helpers do not assert
  full chart realization. In
  `Berstein.Mixed39.target_mem_of_realization`, the premise that
  every point of [4.3775, 4.44537] has an eligible arm pair is still open in
  Lean. The original C++ numerical results and interval registry are
  unchanged.

The narrow import mode only creates temporary files. It selects individual
pinned Mathlib imports rather than importing all of Mathlib, and extracts
unchanged declaration bodies for the required upstream bridges.
It does not patch the upstream checkout.

## Grouped bitmap and successor replay (November 28)

[Grouped replay and trust boundary](grouped/README.md) extends the same
physical 1211/1211 cell to all 27 original adopted parent atoms. It
reuses the actual endpoint proof above and verifies a physical
successor step, actual destination ratio, and original admitted
child atom. A separate executable four-geometry run checks the grouped
and ungrouped finite witnesses against the same original bitmap.
This still does not give full recursive closure or a spectral interval theorem.
