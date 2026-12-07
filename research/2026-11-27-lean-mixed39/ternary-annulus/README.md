# Lean port of the old length-four interval and the ternary 33 bridge

This is a private draft addition using the pinned #40 toolchain and the
unchanged numerical releases. The old length-four finite graft and the
all-scale bridge are **different theorems**.

## Original finite length-four graft

`finite_release_sound` is the kernel theorem that the semantic atlas,
all successor rows and the true physical graft checks imply
`[4.51050494, 4.51125527] ⊆ M₃ ∩ L`, with classical L.
The original 16 non-atomic wide types are grouped into ten shared-root
charts. The exact selected types in the immutable bitmap are checked;
the chart flags are only the parameters for a physical comparison.
A two-digit half-band is not silently counted as two adopted atoms.

The frozen 30-state graph, 414-label semantic atlas, all 30 ratio
caches and the full physical graft accepted. Wrong extension and tag
controls failed; erasing a necessary actual graft bit failed too.
See [entrance log](length4-entrances.log) and
[successor replay receipt](replay/verification.json). Runtime data
acceptance is not full reduction of the table in the kernel.

## All-scale ternary 33 bridge

- `H_is_word_33` identifies `H(x)=(x+3)/(3x+10)` with the
  continued-fraction action of 33. `repeat_cross`,
  `all_scale_displacement` and `normalized_den` give the exact
  formulas at every scale; `scales_tend_to_zero` proves contraction.
- `fixed_height_mem` is an unconditional theorem:
  `(9812−53√13)/2133 ∈ M₃ ∩ L`. It uses the actual arms ending
  in all 3s, the [uniform 4.51 guard](TernaryAnnulusGuard.lean)
  for every noncentral location, and the shared legal splice proof.
- `seed_overlap` checks 35 strict normalized comparisons,
  including all four cross-scale overlaps, for real scale t ∈ [0,1].
  `seed_bin_check` verifies all 152 endpoint tests used for the
  normalized derivative bins. `sq_ratio_between_endpoints` supplies
  the endpoint-to-all-scales theorem. These instantiate the coefficient
  formula enclosures with the 76 actual greedy automaton streams.
- `seed_upper` and `seed_lower` prove extremality in their initial
  automaton context, `insertion_language` proves that the suffix
  preserves that tail language after arbitrary insertions, and
  `keep_shape` proves the retained-ending denominator-ratio enclosure.
  The original 19 actual seed bitmap addresses passed a separate Lean
  check and removing a required bit failed. A finite-cycle
  checker also established that all 76 actual seed atlas labels
  are equal to their chosen greedy streams (see [atlas label
  replay](atlas-labels.log)). All 38 actual seed arms passed their
  all-scale legality, state, parity and shape tests. The exact
  `seed_value_formula` and `whole_den` lemmas also identify the
  normalized expressions with real continued fractions and the
  actual composed continuant denominators.
- `normalized_annulus` glues the realized bands at all scales to
  the common limiting height. The remaining obligation is to connect
  the verified seed arithmetic and exact physical ratio to a
  `RealRow` of the actual length-four atlas for every n, then
  assemble the two finite chains at each scale and apply that gluing theorem. This draft does not yet prove the entire
  all-scale interval, let alone [√20, α] or the whole component.

## Reproduce

Prepare the existing [mixed overlay](../spine/r39/README.md), then run
`verify-annulus.sh BUILD_DIR [DATA_DIR]`. The optional `DATA_DIR`
enables both actual input/entry runs, with a hash gate. To make the
data, rerun the immutable
[length-four prepare and unpack scripts](https://github.com/K-Yamada-2002/Berstein/tree/67972240df2cc3e867df7f35b6206ce3bac9c6cc/research/2026-11-22-length4)
with output prefix `candidate` and unpack the mask as `adopted.bin`.
Then run:

```sh
python3 fixtures/emit-atlas.py DATA_DIR > DATA_DIR/atlas.dat
bash verify-annulus.sh BUILD_DIR DATA_DIR
bash replay/verify-length4-full.sh DATA_DIR OUTPUT_DIR
```

Retain the output directory for checkpointed scope accounting. The
optional `MEMO_BUILD_DIR` with the [memo preparation](../replay-memo/README.md)
uses the faster equivalent checker; otherwise the standard independent
checker is used. Witness proposal tools are not proof assumptions.
