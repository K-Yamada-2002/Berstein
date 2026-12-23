# Positive-scale right annuli, up to but not including α

The kernel theorem `RightAnnulusRelease.open_right` connects the
already checked finite span to **[4.52074679392250, α) ⊆ M₃ ∩ L**, using
the same accepted length-four successor table. Combine with the older
left spine at the exact common rational if desired. The formal
arithmetic expression `limitHeight` agrees by definition and
`alpha_mark_value` with the previously identified marked value α.
The point α itself and the exclusion on its right are not claimed here.

1. `RightPeriodNormalization` uses the two fixed-point vectors of the
   Mobius period. The lower eigenvalue is the inverse of the upper one.
   After dividing by the common positive dominant scale to the n-th
   power, the denominator is affine in the small scale; the normalized
   displacement is a constant numerator divided by that affine form.
2. In `AnnulusScaleSeed` and `AnnulusScaleAddress` the last copied period
   fixes parity, suffix shape and legal collar for all n. The selected
   type bits and their band cover are independent of the insertion count.
3. `AnnulusScaleRatioGate` checks the actual model's lower-ID labels
   against the two endpoint parameter values 0 and rho. It uses
   65-digit exact enclosures of the periodic input labels. Positivity
   lets the affine (unsquared) ratios be interpolated before squaring
   back to the model's exact bin cuts.
4. `AnnulusScaleHeightGate` and `AnnulusScaleChainGate` check strict
   neighboring overlaps and the normalized cross-scale join. The first
   annulus overlaps the finite bridge at its exact upper rational.
   They also ensure that each physical lower band edge is above
   the completed noncentral guard's cap. No sampled n implies the
   universal inequalities: these are boxes over the full parameter interval.
5. `RightAnnulusRelease` checks all five guard packs against the exact
   words of each same ordered seed. Success gives physical realization,
   the all-level noncentral bound and the constructive classical L
   splice. Its final open endpoint theorem needs no closure assumption.
   `closed_right` is conditional on membership of α itself.

Actual Lean executions checked 45 addresses, 90 side shapes and collars,
1,188 selected type instances, 90 ratio-endpoint boxes, 45 height
gates, 44 adjacent joins, the one-step scale link and the
finite-to-periodic link. The combined gate matched all 225 guard
reference root groups to these same seed templates (9,960
pointed trees). Dropping a required type, omitting a reference level
or replacing an adjacent join with a distant one fails.
The new theorem uses only the standard three Lean/Mathlib axioms.
The previously accepted 5,851,660 successor rows are reused by hash,
not replayed inside the kernel or repeated in this run.

[pinned receipt](release-receipt.txt). The independent exact-rational
Python [probe](audit-normalized-period.py) checks the same numerical
inequality margins via direct matrix arithmetic, but is not a proof premise.

## Replay

Build the adjacent [fixed-graft](../fixed-collar/spectra/README.md)
and [guard reference](../periodic-guard/README.md) proof units first.
Use the same pinned numerical checkout, Lean 4.32.1 and exact graph
inputs. Then:

    bash verify-open-annuli.sh NUMERICAL_CHECKOUT FIXED_SPECTRA_BUILD PERIODIC_GUARD_BUILD DATA BUILD

The proof script compiles the exact normalization, addresses, all-scale
ratio/overlap checks and top composition; the executable checks the
literal graph and reference data using those same definitions.

The subsequent task is an exact α witness (or closure theorem for the
two spectra) and, separately, the right-adjacent exclusion. Do not
use an arbitrary cutoff followed by 2s for the periodic α word:
some phases raise a noncentral height past α.
