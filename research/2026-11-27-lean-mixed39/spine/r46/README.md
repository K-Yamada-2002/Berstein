# Join the released #46 interval at a rational value inside the overlap

All-position guard, interval realization and one-sided growing-separator
construction are kernel-checked. The root remains the original
`111321 / 121331` with six forbidden words. We use floor 4.373676788060,
just above the exact #46 floor but strictly below W13's upper point
4.373676789. Thus no separate radical extremizer argument is required to
join the two formal pieces.

- `R46Guard.noncentral`: all 64 noncentral positions near the mark plus
  the two directional bulk trees. The prefixes are checked in the
  appropriate direction on each side, not assumed legal across the mark.
- `R46Physical`: actual chart 1352, bin -61, types 17–30,
  with directed bounds and a kernel-checked atom erasure control.
- `R46Guard.sharp_both_sound`: conditional inclusion of the entire
  interval [4.373676788060, 4.37373] in ternary Markov and classical
  Lagrange spectra; the latter follows from the padded one-sided
  construction and the verified Perron bridge.
- `R46Guard.four_releases_sound`: conditional glued range from the
  exact #52 cap to 4.37373, via R7 and W13. It introduces no axioms
  beyond propext, Classical.choice and Quot.sound.

The compiled checker accepted the real 60-state atlas (604 distinct
periodic labels), all 60 ratio caches, the real entry and 27 adopted rows
in one root cell. Changed word and common tag, erased root atom, and an
erased necessary child atom were all rejected. **The complete #44/#46
successor table (3,600 geometries and 23,754,172 adopted rows) was not
replayed in Lean in this slot.** Neither kernel implications nor these
entry checks alone give actual end-to-end acceptance.

## Rebuild

Retain the checked parent and pinned #40 Lean source/overlay; set
`LEAN_PATH` to those paths and the pinned Lake paths. Run
`bash verify-r46-lean.sh` in this directory or supply the prepared
candidate, atlas and bitmap paths as its three arguments.

The candidate/bitmap are the immutable #44 input at
`77c1b1c93f2b108e6c8313b3725375c72d24fec3` under
`research/2026-11-29-evening-palindrome/`. Its `verify.sh` supplies
the preparation commands and reconstructs the 11 bitmap chunks. Keep
`base.dat`, `candidate.dat`, `candidate.json`, `adopted.bin`
and `generate-selective.py` in the input directory. Copy the
`entry.json` included here, derived from #46's original physical chain
at `c6f7a08f8f304affacc219cda27c7fd6fd7fed61`: take the single
physical chart and place its lower floor at the stated rational bound.

Use the common proposers `assemble-labels.py`, `shape-tags.py`,
`emit-sem-data.py`, `direct_cert.py`, and `emit-lean.py` from #40's
`lean-r7/fixture` as in the parent outward recipe, together with
`emit-r46-root.py`. The root emitter's stdout must equal
`R46RootData.lean`. Expected SHA-256 inputs:
see `input-sha256.txt`. These proposers are untrusted; the Lean checks
cover their input claims. No main, registry, or upstream change.
