# Exact outward guard and the #52 three-piece Lean replay

This supplements PR #40 with the exact #52 lower extent. The numerical
registry and the pinned upstream project are unchanged.

The Lean kernel checks `larger_eq_radicals`, identifying the exact lower
extent as 1345911311/615483554 − √10/446326 + 6√252590/1379, approximately
4.3734767033560412904. `sharp_both_sound` proves that checker acceptance
implies inclusion of the entire exact #52 interval in the ternary Markov
spectrum and the classical Lagrange spectrum. `three_releases_sound`
also joins the R7 and W13 pieces and reaches **4.373676789** on the right.
It does not establish the rest of the component containing 4.52; a
certified lower extent need not be the true left endpoint of that
component.

The analytic proof checks both directions of the guard, including
windows crossing the marked digit, and proves the two exceptional
bounds by an exact periodic-tail comparison before any crossing. The
one-sided construction uses growing separators and the existing
Mathlib/Perron bridge. See [the proof outline](SHARP.md) and the
[axiom audit](sharp-axioms.txt).

The physical entry, ratio caches and the semantic atlas of the frozen
#51/#52 data were accepted by running Lean. The invalid word, common tag,
and erased required root atom are rejected in the same run. The full
successor-table replay is separately reported in
[`replay/verification.json`](replay/verification.json). The watched
inputs are checked against fixed SHA-256 fingerprints, witness
generation is untrusted, and independent accounting checks the exact
row counts on disjoint geometry ranges. **This is an execution of the
sound checker, not a kernel reduction of the full table.** Earlier
R7 and W13 acceptance records remain separate.

## Build and replay

1. Retain the pinned `R7_WORKDIR` from the neighboring #40 scripts:
   `verify-r7-lean.sh`, `verify-w13-semantic.sh`, `verify-classical.sh`.
   Set `LEAN_PROJECT_ROOT` to the same pinned Lean project. The upstream
   source is not modified.
2. Reconstruct the immutable graph, mask and atlas as in
   [OUTWARD-LEAN.md](OUTWARD-LEAN.md) using the released #51 folder.
   The #52 widening changes only the accepted root span, not the graph
   or mask. The atlas is untrusted proposed data.
3. Run `bash verify-outward-lean.sh BUILD_DIR [graph.dat atlas.dat adopted.bin]`
   to rebuild the analytic proofs, optionally adding the actual atlas and
   root check. All generated finite trees are compared to the sources.
4. Run `bash replay/verify-outward-full-delivery.sh DATA_DIR OUTPUT_DIR`
   for a separate cold replay of the original table. The wrapper uses
   the standard upstream exporter. Its output need not be trusted; the
   unchanged Lean checker verifies it.
