# Late controls and resume guide (all bitmaps provisional)

## Direct test around 4.1

The three-letter choice `131,132,231` uses only 18 sides / 324 geometries
and the exact background cap `√2805/13`. Its all-2 splice must allow
one digit 3 at context `13`; all 25 ordered context joins were checked
with the actual pads. The other four contexts need no pad. Use
`python src/pad-live-ternary.py` from the generated chart directory.

The old #43 coordinate projection gives the **same starting bytes** in
this test and in the single-ban `131` comparison. The initial physical
chain in the ternary test covers `[4.080861,4.177265]`. After two full
deletion passes (1,909,249 rows), the guarded chain was still
`[4.08174,4.17447]` in 40 bands from 37 roots, with exact BigInt
physical bindings and a separate raw-radius-8 all-position guard.
The ordinary third pass split this into components. On that mask the
largest physical component was approximately [4.081774,4.128135].
The exact narrow focal range [4.09999,4.10001] is carried by a single
marked root, 1211/211, and persists on the separately recorded passes.
All these statements are **about binding to provisional bitmaps**.

The coordinate-aware supplement adds 528,284 bits never contained in the
original, keeping the comparison mask’s bits unchanged. On three matched
one-geometry controls, the additional bits retain 288 of the 671 old
losses (g41), 334 of 587 (g103), 191 of 465 (g193); they did not create
an incumbent loss in these controls. They did **not** repair the four
worst fixed cells (g9 and g26); the independent exact checker still
rejects them in both masks. These four all pass with *universal* children,
and even replacing both shape intervals by their midpoints did not rescue
them on either tested mask. For example, a universally filled child at
g80, bins −66 and −65, gives an independent single-vertex witness for
selected g26/bin−92 rows. This is evidence for a child-coverage issue
in this sample, not a gap in M or an impossibility of the grammar.

A depth-five focused refinement recovered the physical test window
[4.12813,4.12825] on the first adjusted replay. Independently of any
mask, the eventually-all-2 word using marked arms 1221122 and 221333
has verified value `7452688/1809433 + 24117√2/3618866`, approximately
4.128222097332079; the radius-10 all-position guard bounds all
competitors by 4.12. The same long-block concatenation as for the other
explicit points proves this one lies in L as well as M. It lies inside
a previous provisional hole, not in a proved spectral gap.

## Search changes and controls

- Stock comparison endpoints were memoized by their exact tagged
  one-side key. Three controls of 16 geometries each had byte-identical
  outputs; CPU times 14.731→11.039, 17.290→14.042, 12.799→9.428 seconds.
  Continue to use unchanged independent endpoint replay for proof.
- A short fixed witness per parent is not interchangeable with adaptive
  replanning. Freezing just one in next-short5 removes 174,611 on the
  first ordinary pass; backwards propagation erases the other 7,769,565.
  A separate shortcut control allowing shortest paths and up to
  three additional distinct single-path children per atom on the
  4.1 chart still erases every row in 126.224 s (1,874,429 witness
  groups). These are negative results for the frozen path policy.
- The traditional split restricted to individual prefix cylinders
  cannot be applied uniformly here: in the 4.1 trial, at prefix
  `11`, the split between the `3` and `2` child cylinders has a gap
  whose rigorous lower bound exceeds the rigorous upper width of the
  *entire* smaller side (width/gap < .071). That rules out the simple
  Hall inequality at that split, not other gap presentations.
- The independent BigInt root check previously printed the field
  `pinned_old_overlap` unconditionally after verifying the claimed
  join. Its source here now names that field `claimed_graft_join_exact`
  to avoid mistaking two exact graft-bound endpoints for an overlap
  with the already proved component.
- A conservative rounding-aware comparison against reflection
  `(a,b,k,t)↦(b,a,−k−1,t)` found small but nonzero disagreements on
  the same chart. Numerical symmetry was not assumed, and the extreme
  bin 140 has no reflected mate. A future formal symmetry lemma
  would need to account for the real ratio intervals explicitly.

## Checkpoint parts

Under `restart-late/`, concatenate lexical `near41-??`, `only131-??`
or `short5-??` and restore using `src/pack.py unpack` with the raw
SHA-256 listed in the corresponding pins file. These are snapshots
after ordinary passes 3, 2, and 7 respectively. No witness cache is
serialized. Verify the immutable candidate.dat SHA before resuming.
For short5 specifically, the checkpoint came from a clean stop between
rounds, not from truncating a write. The repo's proof registry and
public-facing figure have not changed.

The attempted intermediate solution of adding 554 non-spine catalogue
moves (one arm begins with the forced 3) still fails all four high-loss
cells on both compared child masks. The sharper next test is to
**eliminate deterministic DFA context 13 altogether in this grammar**:
the sole legal continuation is 3 and takes the state back to the empty
suffix, so (K_{13} = [0;3,K_{\epsilon}]) in the corresponding tail-map
notation. Rebuild the geometry so the mandatory digit is incorporated
before testing a band, and check closure in the reduced graph. Merely
adding more pair moves is not equivalent: it retains every intermediate
atom obligation. Transport and reference audits must be redone for the
actual reduced graph; no claimed proof here uses this proposed step.
For the matrix convention [[a,b],[c,d]], absorbing this digit gives
[[b,a+3b],[d,c+3d]], flips parity and maps c/d to 1/(3+c/d).
The physical tail set and ordered endpoints do not change. Regenerate
the relative slope enclosures from the new matrices instead of copying
the old ratio-bin labels.

## Upper chart: late exact controls

After 22 cached deletion passes following the initial passive-mask run,
the short8 snapshot still supports a 49-band *physical* join
[4.37021402,4.37373]. Its exact independent BigInt comparison and separate
raw-radius-19 cap checks passed. At the bottom, root 11133/12121
has an independent physical enclosure spanning [4.37021401,4.37021402],
and its exact maximal competing value is (194+150√23)/209 inside that
tiny bracket. This is ready to refine the endpoint if closure is
eventually proved, but proves no interval now.

A next-step audit using the unchanged independent overlap test isolated
one defect among 46 selected parent cells (991 atoms total): geometry
1156, ratio bin 96, atom 10. The other 45 selected cells independently
pass against the same full 22-pass children. A root-band audit can pass
despite this precisely because it only binds marked roots to proposed
atoms; it does not certify successor closure. Target the physical
band [4.371294,4.37134408] or this particular one-step deficit on resume.

Under restart-late/, top22-?? reconstructs that exact snapshot.

This local defect is narrower than the physical seam: a focused
depth-five binding on the next snapshot replaces the entire disrupted
window with a different guarded root. Independently, adding **only
ten** previously absent child atoms on g896 bins 43/44 and g1197 bins
−64/−63 restores the original g1156/bin96/atom10 one-step test
(see the recorded add-only list). The newly added atoms themselves
fail independent successor checks in both child geometries, so this
is a diagnosis, not a way to declare the mask closed.
