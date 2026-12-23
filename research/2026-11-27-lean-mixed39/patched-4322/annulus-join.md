# Remaining 33-insertion join, a concrete row

Seed 0 makes the alignment unambiguous. Its physical words at insertion
level n are `1212 (33)^n 33321` and `1311 (33)^n 33331`. The atlas states
are 11 and 17, so geometry is 347. The grid exponent is −16 (index 124
in the −140…140 grid), and the bit is type 27, whose actual band is
[26/32, 28/32]; the flat address is 3,124,219. The generic address
checker verifies the graph's actual band, not a guessed conversion from
the type number. The same check has passed for all 19 seeds.

The remaining assembly can use the following equalities in this order:

1. Match the two states in each seed with its actual `RealSeedArm`
   entries. `all_seed_words_sound` gives each model's `WellWord` for
   every n. Keep this independent of numerical ratio arithmetic.
2. For the four label slots in each row, `atlasLabel_value` identifies
   actual lower/upper atlas labels with the greedy streams. For the
   denominator use slots 0 and 2 (the *lower after prefix parity*, not
   necessarily the smaller unprefixed tail); `emptyIdx` identifies
   that lower-ID with the model anchor.
3. `whole_den` and the checked `linked_denominator` identify each
   true anchor denominator divided by `ev^n` with its existing
   `denAt` expression at `t=rho^n`. The factor `ev^n` is positive and
   common. `scale_ratio_from_normalized` cancels it; use the two
   certified endpoints and `sq_ratio_between_endpoints` to put the
   squared ratio in the *actual* model cut interval
   [powerBin(exp), powerBin(exp+1)]. Endpoint strictness is more than
   the row constructor requires. Bind each `binIndices` entry to
   its checked actual exponent; do not use a rounded grid enclosure as
   a substitute for equality of the cut.
4. `address_constructs_row` now gives one actual `RealRow` per seed
   and n, with exact model knots. Using `seed_value_formula` and
   `coefficient_v` / `coefficient_z`, rewrite the physical endpoints
   as fixed height plus `rho^n · rowVal` at those actual knots. This is
   why both bounds in step 2 matter even though the ratio uses two of
   the four labels.
5. Apply checked row soundness at fixed n, assemble the finite chains
   0…10 and 11…18 using the recorded strict comparisons, and use the
   four cross-scale comparisons with `normalized_annulus`. The
   common limiting height has a separate kernel proof of membership.

Observed in this pass: exact address/knots, generic row constructor,
formula syntax and real affine denominator identity. The actual
arbitrary-n wiring of all five steps into one theorem is not yet built.

The generic operations of steps 2 and 4 are now assembled in
`AnnulusPhysicalEndpoints.address_constructs_scaled_band`; the formulae
are still premises to be supplied for each concrete seed.
