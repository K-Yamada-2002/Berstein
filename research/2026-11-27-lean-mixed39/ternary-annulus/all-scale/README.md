# All-scale 33 insertion and its two finite neighbors

On the existing length-four graph, Lean now proves
`annulus_rational_release`: the finite certificate acceptance
hypotheses imply `[4.51050429, 4.51050502] ⊆ M₃ ∩ L` for classical
L. This is the infinite ternary 33 construction (not a finite list
of insertion levels and not the earlier double-four construction
in the numerical registry).

- `AnnulusScaleMath` places the squared ratio of the normalized
  continuant denominators in its exact rational-power bin at every
  real scale in `[0,1]`, from the two endpoint tests.
- `AnnulusActualRows` binds the 19 seed addresses, all 76 periodic
  labels and all 38 legal arms to actual physical rows at every
  insertion count. Both actual graph knots remain attached.
- `AnnulusRelease` joins the two finite chains at each scale,
  handles exact touching knots by equality of the actual chart
  evaluations, uses overlap of adjacent scales, and includes the
  exact limiting height by its periodic-tail construction.
- `AnnulusReuse.joined_sound` also consumes the two adjacent finite
  graft covers: `[4.50928, 4.51125527] ⊆ M₃ ∩ L`. The lower
  grafts retain their original fixed prefixes; their 4.50925 cap
  is proved at every position using radius-five decision trees.
  The graph and mask have not been changed.

The concrete graph, atlas and mask were checked on Lean 4.32.1
(`f054605aea4b840552cca2e725580bffd1e1b704`), Mathlib
`520045ab14e26149ee970e2e617ca04b09bde5d6`. The positive combined
entry routine checked all three atlas profiles, all 19 addresses and
real band knots, all 15 selected reuse graft groups and 10 old
groups. It rejected each of 19 individual seed-bit erasures and one
required finite-graft bit erasure. The [fresh successor replay](receipts/fresh-all-rows.json)
covered **5,851,660** adopted rows across all 900 immutable geometries.
The theorem/audits use only `propext`, `Classical.choice`, `Quot.sound`.
The full closure bitmap was accepted by running Lean, not reduced
as a single kernel proof; the existing memo proof transports exact
acceptance to the original grouped checker.

## Reproduction

Use the unchanged [annulus build and inputs](../README.md) and
prepare its `LEAN_PATH`. Then run
`bash verify-join.sh DATA_DIR BUILD_DIR` and
`bash ../replay/verify-length4-full.sh DATA_DIR REPLAY_DIR`.
The optional archived data producer `reuse-fixture/emit-reuse.py`
reads the three unchanged archived root recipes and computes the
new inward exact rational covers. It is not in the trust base.
No main, interval registry, public visibility or upstream changes.
