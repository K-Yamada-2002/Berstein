# All-scale noncentral guard for the 45 right annuli (2026-12-11)

The finite 93-entry spectral extension remains in
[fixed-collar/spectra](../fixed-collar/spectra/README.md). This directory
addresses one different obligation for the last periodic annuli approaching
α. It does **not** claim a larger verified interval.

* `AnnulusWindowPilot.five_period_window`: for any n ≥ 5, a 49-symbol
  window lies in a region that maps to the same 49-symbol window at n=5.
  Near the inner end preserve the coordinate (including any part on the
  opposite arm); near the outer end shift by 12(n−5), preserving the
  suffix and the index in the actual exterior tail. In the interior,
  pick the residue modulo 12. Noncentral centers stay noncentral.
* `AnnulusStreamWindow` and `AnnulusGuardTransfer.all_periods_bound`:
  transport the actual digit windows, then apply the same tree proof to
  those finite prefixes. This transfers the bound with **no approximation
  error**, rather than comparing two complete continued fractions.
* `AnnulusCollarTransfer` and `AnnulusTemplate`: a cutoff shifted by
  a whole number of periods has exactly the same legal suffix and tail,
  including its four-digit collar. The five-period reference uses
  the actual two external tails, not an assumed new legal completion.
* `AnnulusFamilySpectra.template_height_both`: with the noncentral
  guard and the same fixed template, a *realized* marked height ≥ the cap
  belongs to ternary M and classical L. It calls the already checked
  padded splice, including the bound for its truncated references.
  Choices of arbitrary legal tails, not just a fixed extremizer, enter
  the soundness theorem.

Lean execution accepted **225 reference roots** (45 per level n=1,…,5)
and **9,960 pointed trees**, using the exact cap **4.52078001**. The
checker compared each of the literal ordered words, both ban sets and
the cap to the 45 templates assembled from the pinned numerical
`exact-annulus.mjs`. Removal of a necessary pointed case rejected.
Those finite acceptances are Lean execution, not kernel reductions. The
transport and spectral soundness theorems are kernel checked using
`propext, Classical.choice, Quot.sound` only. The speculative phase
transfer and sample geometry scans in the previous note are now replaced
on this obligation by the general theorem.

## Reproduce

Use the same Lean 4.32.1 and #40 overlay. First build the preceding
[finite-graft checker](../fixed-collar/spectra/README.md) with the
generalized `RightFixedSpectra.lean` in this draft. Then run:

    bash verify-annulus-guard.sh NUMERICAL_CHECKOUT FIXED_SPECTRA_BUILD BUILD

The proposer regenerates the reference data from two source files
pinned by SHA-256, and the script verifies the generated reference
files before compilation and replay. The search choices do not enter
the proof. [Axiom and execution receipt](annulus-receipt.txt).

## Next obligations, in dependency order

1. Bind the 45 indexed seed descriptors to the same original length-four
   atlas, adopted types and ratio cuts. Build an exact all-n geometry
   validator in the style of `AnnulusScaleRows` and
   `AnnulusExactCuts`, not a string equality of rendered ratios. With
   the two prefix maps and the even period, use `RightPeriod.period_cross`
   and cancel the common positive `lambda^n` from both denominators.
   Then check the remaining affine factors at the endpoints of the
   parameter interval [0,rho]. Also carry unchanged suffix memory and
   the shape bounds through the last 2–4 digits.
2. Use that exact row to carry the original successor semantics and
   four-digit collars to each physical band at arbitrary n. Invoke
   `template_height_both` here with the same ordered joined template
   and a certified lower-band edge above the guard cap.
3. Check strict adjacent overlap within each level and the one-scale
   overlap after normalization, plus the first junction with
   4.5207942258920013776966. Then use shrinking positive scales to
   obtain every point up to α. The point α itself still needs a
   closure theorem for both spectra or its own periodic witness and
   splice, rather than rounding a large finite index to α.
4. An assertion about the adjacent gap or the right endpoint as a
   maximal-component claim additionally uses the separate exclusion
   proof. No exclusion or new gap was checked here.
