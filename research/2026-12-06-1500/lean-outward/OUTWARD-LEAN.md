# Connect the outward-only release to the classical spectrum

This follows the previous kernel pilot for PR #51, using precisely
`13111312121213` outward on both arms (not in the same chronological
direction). The rational interval is `[4.37347670336, 4.37347684]`.
PR #52's sharper exact algebraic cap is **not** formalized here.

- `OutwardSuccessor`, `OutwardRootData`, and `OutwardReceipt`
  connect the actual geometry 3389/bin -3/type 15 to the same analytic
  graph semantics as W13, then to an explicitly ternary Markov witness.
- `OutwardPad` checks 39 suffix states and rejects the pad-2
  mutation on context 312131. Padding digit 1 occurs on the special
  suffixes 2131 and 312131; all other pads add another 2 to the
  all-2 separator, consistent with the published padding.
  Every window of length at most 41 across the 64-twos separator
  fits in one side's outward or reversed language. The mixed seam
  itself need not obey either whole language.
- `OutwardSpliceGeom` adapts the index geometry from the earlier
  R7/W13 realization. `OutwardPerron` uses copied windows near marks,
  and the two already checked directional bulk trees away from them.
  `OutwardClassicalReceipt.both_sound` gives ternary Markov and
  classical Lagrange membership under the single certificate
  acceptance condition. The irrational classical witness has the
  spliced ternary continued fraction. `example_classical` proves
  unconditional classical L membership of the exact pilot point
  already proved to lie in M.
- Compiled acceptance of the actual semantic atlas, the 82 ratio caches
  and the physical entrance used the hash-pinned #51 bitmap. The
  changed transition word, wrong common tag, and cleared physical atom
  all reject. The global graph has 6,724 geometries and 4,167,714 rows;
  the actual root one-step check additionally accepted all 26 selected
  rows of its bin and rejected a needed descendant bit deletion. The
  full graph has **not** been replayed in Lean here. The release's
  independent C++ certificate still stands as before.

## Rebuild

Use the Lean/Mathlib pins and prepared R7/W13 overlay at private #40
commit `18606c1c51d558bc8bacef43b8cca120420ef704`; run its
`verify-classical.sh` first. Put this directory, that checked source
directory, overlay, and the same Lake paths in `LEAN_PATH`. Compile
with `lean -DautoImplicit=false -o NAME.olean NAME.lean` in order:

```text
OutwardGuard OutwardCases OutwardAll OutwardRooted OutwardPoint
OutwardPad OutwardSpliceGeom OutwardPerron OutwardSuccessor
OutwardRootData OutwardReceipt OutwardClassicalReceipt
```

The actual input comes from the immutable #51 directory
`research/2026-12-06-r7-outward` (main snapshot
`079a9962d240ad07361784440db73a463a4a7501`). Run its numerical
`verify.sh --local-only` with an `AUDIT_WORKDIR` to obtain the
fixed candidate, JSON and bitmap. In that directory also retain
`base.dat` and copy `generate-selective.py` from the published
base-atlas source. Copy `entry.json` from the release directory.
Use the passed-through Python witness proposers under #40's
`fixture/`: copy `assemble-labels.py`, `shape-tags.py`,
`emit-sem-data.py` and `emit-lean.py` into one staging directory
with the `direct_cert.py` and `emit-outward-root.py` from this
directory. Then run:

```sh
python3 assemble-labels.py "$data" > "$data/periodic-labels.json"
python3 shape-tags.py "$data"
python3 emit-sem-data.py "$data" > "$data/atlas.dat"
python3 emit-outward-root.py "$data" > /tmp/OutwardRootData.lean
cmp /tmp/OutwardRootData.lean "$source/OutwardRootData.lean"
lean --run "$source/OutwardAtlasIO.lean" \
  "$data/candidate.dat" "$data/atlas.dat" "$data/adopted.bin"
```

The Python output is untrusted input to Lean. See `outward-axioms.txt`
and `outward-input-sha256.txt`. The new theorems introduce no axioms
beyond `propext`, `Classical.choice`, and `Quot.sound`. Neither
this draft nor the classical reference changes main or pinned upstream.
