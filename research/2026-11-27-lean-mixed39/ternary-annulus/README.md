# Lean arithmetic pilot for the ternary bridge of #15

This checks the reusable real-algebraic part of the 33-insertion
argument, not a graph replay or a new interval theorem.

- `H_is_word_33` identifies `H(x)=(x+3)/(3x+10)` with the
  actual continued-fraction action of the word 33.
- `repeat_cross` proves the exact cross-ratio multiplier
  `ρ^n` for every n and `scales_tend_to_zero` proves contraction.
- `all_scale_displacement` and `normalized_den` give the
  formulas for the normalized band displacement and denominator
  after any number of 33 repetitions.
- `ratio_between_endpoints` proves the endpoint-only bin check
  for an arbitrary positive affine denominator.
- `bridge_fixed_height` computes the marked limiting height
  `(9812−53√13)/2133` exactly. This is an algebraic identity,
  not by itself a spectral membership claim.
- `normalized_annulus` proves that two chains contracted by successive
  powers of ρ cover the interval up to their common limit, given
  membership at the fixed height, sound bands and consecutive
  normalized overlap inequalities.

The frozen 19 seed instances, window guards, linear-fractional
overlap checks and the rest of [√20, α] remain to be connected.
Compile `TernaryAnnulus`, `TernaryAnnulusGain`,
`TernaryAnnulusDen` and `TernaryAnnulusGlue` in order using the pinned #40 Lean path.
The [numerical source](https://github.com/K-Yamada-2002/Berstein/blob/67972240df2cc3e867df7f35b6206ce3bac9c6cc/research/2026-11-25-ternary-bridge/README.md)
is unchanged.
