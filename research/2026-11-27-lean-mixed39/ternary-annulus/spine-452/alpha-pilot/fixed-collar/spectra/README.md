# Right finite grafts: both spectra (2026-12-11)

On the same length-four graph and the same 93 genuine physical entries as
the parent directory, Lean now checks the missing noncentral peak bounds
and proves the one-sided splice constructively. The checked finite span is
**[4.52074679392250, 4.5207942258920013776966] ⊆ M₃ ∩ L**, with classical L,
conditional on the recorded exact replay of the original 5,851,660 adopted
successor rows. It touches the earlier verified span at the exact common
rational 4.52074679392250. This is a formalization of the known finite part,
not a new numerical interval, the exact endpoint α, or the gap exclusion.
The distance from this rational endpoint to the numerically already known
exact α is about 3.85 × 10⁻²².

* **Protected noncentral pruning.** Fixed-digit disagreement may prune, as
  before. A forbidden word may prune only if it lies in one actual arm
  and uses an appended digit. A ban inside the frozen root or across the
  marked 3 does not prune. The last four digits of each fixed arm are
  precisely the collars kept legal by the old successor realization.
  All 1,647 pointed finite trees over 93 roots are accepted by Lean kernel
  reduction (39,273 encoded nodes). Every bound at a live leaf
  is a whole rational enclosure for unrestricted ternary residuals.
  Far from either root end the radius-three table checks all 729 pairs
  of three outward ternary digits for the two symmetric bans. Its exact
  legal-window upper bound at a 3 is 3429/760. For a digit ≤ 2 use the
  same unrestricted tail box.
* **Constructive splice.** Larger marked symmetric copies, with a growing
  margin of 2s on each side, are compared to the same root with both
  arms truncated and padded by 2s. Since none of the three bans ends in
  2, this truncation introduces no new forbidden occurrence. If a
  comparison window crosses a slot boundary, both descriptions are
  constant 2 on the overhang. For every fixed comparison radius this
  works sufficiently late. Marked heights approach the target, all other
  late heights remain bounded above in the limit, and the existing
  Perron theorem turns the resulting one-sided limsup into classical L.
* **No unverified choice of the geometric root.** The proof chooses a
  physical band for x and uses that very band for its infinite tails,
  matching the ordered fixed words, both collar lengths and the cap
  against the band's exact lower edge. Native Lean checks all 93 joins,
  186 collars and 2,449 selected type entries over the same input bytes.
  Deleting a required row or changing the collar is rejected. In the
  kernel, deleting a pointed case, truncating a tree, reducing the cap
  below the actual near bound (but above the bulk bound), and changing
  whether a forbidden word touches the frozen/outer boundary are tested.
* **Trust boundary.** The kernel checks `span_both`, the full finite tree
  archive, the rational arithmetic, center dominance and the splice.
  The actual geometry input, atlas, bitmap and finite entry checks are
  executed outside kernel reduction. The complete successor replay is
  the previously archived [length-four receipt](../../../../all-scale/receipts/fresh-all-rows.json);
  this run reuses it, does not claim to rerun its 5,851,660 rows, and
  checks the same input hashes. No `sorry`, extra axiom or `native_decide`.

## Replay

Pinned Lean 4.32.1 (f054605aea4b840552cca2e725580bffd1e1b704), Mathlib
520045ab14e26149ee970e2e617ca04b09bde5d6, theory base #40 at 5ba8876a9b95,
numerical checkout 083669d57547acfb40c0aeb1a02b257acd90ace1.
Use the parent [entry preparation](../README.md), its frozen input
hashes, and the #40 build overlay. Then run:

    bash verify-right-spectra.sh NUMERICAL_CHECKOUT PROOF_RESEARCH_FOLDER DATA BUILD

`explore_guard.py` is only a tree proposer. Its output is deterministic,
not a trust premise. The generated Lean bundle checks coverage at all
noncentral positions, not only the cases the proposer declared present.
The archived run used a narrow-import local build to avoid unrelated
spectral projects: it uses the same checked numeric/semantic definitions
and omits legacy unused final spectral theorems from the wide-root and
atlas parser units. The generated physical-entry and collar modules
matched the parent SHA-256 pins before the import-only narrow build. See
[actual replay and axiom lines](kernel-and-entry-receipt.txt).

## Remaining to α (not a claim of verification)

`RightGuardShift.shift_tree` proves that **the tree proof itself** can
be reused across two matching length-24 outward prefixes, with no
continuant diameter loss. The exploratory proposer found tree families
at cap 4.52078001 for all 45 entries and each of n = 1,…,5; it checked
315 sample shape transports from n in {6,7,8,9,17,41,137} to n=5.
These are numerical proposals and tests, not a Lean all-n result.
For the missing geometric lemma use 49-symbol windows: an inserted
60-symbol period block at n=5 admits exactly 12 starts of a wholly
internal window, one per phase. Near each end the same offset and phase
are preserved; when a window meets the inner ends of both periodic
blocks, keep its offset from the central fixed core. External digits
are tagged by their index rather than identified with a fixed value.
After the all-n matching lemma is proved, the existing normalized
annulus formula and exact successor roots still have to be linked and
the closure argument must include α.
