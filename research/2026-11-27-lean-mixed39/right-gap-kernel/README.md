# Exact maximal gap immediately to the right of `α`

The Lean theorem `Berstein.GapExclusion.maximal_common_gap` in
[`GapRelease.lean`](GapRelease.lean) establishes, in both the bilateral Perron
Markov spectrum and the classical rational-approximation Lagrange spectrum:

- both exact `α` and `β` belong to the spectrum;
- `α < β` and the entire open interval `(α, β)` is disjoint from the spectrum.

The values are defined by the following eventually periodic continued
fractions, not by the rounded decimals. Each arm is read outwards from a
central 3, and the indicated period repeats indefinitely.

| endpoint | left stem / period | right stem / period |
| --- | --- | --- |
| `α` | `1212133213121313111 / 313121313111` | `1312123313121313111 / 313121313111` |
| `β` | `1212133213134443113 / 131213131113` | `1312123313123131213 / 131113131213` |

`Berstein.GapExclusion.decimal_enclosures` in `GapNumbers.lean` proves
rational enclosures of width `10^-33` for each value and their difference.
The lower ends are respectively
`4.520794225892001377696984750502221`,
`4.520794225970451307456617049394250`, and
`0.000000000078449929759632298892029`.
`alpha_eq_prior_words` checks exact equality with the earlier 15-digit stem
description, not equality of rounded numbers. The reproduction script
cross-checks those words against the pinned `RightPeriod.lean`.
The already verified interval to `α` is separate; no change to its inclusion
proof, numeric search registry, or left reach is claimed here.

## Proof and change from the numerical reference

- `GapRecentering`: over any bounded alphabet, compactness of the closed
  set of capped words lets us maximize the centered height and therefore
  attain the original Markov supremum at the mark. No assumption that the
  input word already attains its supremum is needed.
- `GapWindows`, `GapFinite`: actual digits are in `1,2,3,4`; use the unrestricted
  terminal interval `[1/5,5/6]` for that alphabet. The exact rational check
  exhausts all physical centered radius-19 windows without assuming a
  reflection orientation. It accepts exactly 22 windows, namely the
  11 expected roots and their 11 reversals. It also verifies 24 forbidden
  words from separate local lower bounds and checks the reversal closure.
- `GapOrder`, `GapGreedy`, `GapExclusion`, `GapTheorem`: instead of trusting
  the numerical program's automaton or live-state calculation, prove the
  first-difference order of continued fractions and check a direct suffix
  certificate. At each possible first improving digit, a verified banned
  word ends at that digit. The finite check includes the transient and all
  periodic phases; a proved period reduction carries it to arbitrary depths.
  Thus the original root is bounded above by `α`, and every rival root is
  bounded below by `β`. The rational comparisons of the rival minima use
  72 digits of each arm.
- `GapMembership`: the endpoint words themselves are 4-letter bi-infinite
  witnesses. All noncentral windows reduce to a finite radius-16 check,
  including those crossing the center and all pure periodic phases.
- `GapEndpointSplice`, `GapEndpointCap`, `GapEndpointLagrange`: splice longer
  and longer blocks of each centered word on the one-sided sequence. The
  correct seam phase for each endpoint is checked explicitly. Radius-20
  windows at a seam still match a window of the original bi-infinite word.
  At all other (nonmarked) positions the height is strictly below the
  endpoint, even after allowing the common-prefix error. At the marks the
  error tends to zero. Apply the existing constructive Perron-to-classical
  theorem to the resulting exact limsup.
- `GapClassicalDigits`, `GapClassicalExclusion`: the reverse direction needed
  to exclude classical Lagrange values is also proved here, not assumed.
  Extract the positive continued-fraction digits of the fractional part of
  an arbitrary irrational; use Legendre's convergent criterion and the
  existing convergent error formula to get eventual upper bounds and
  arbitrarily late near-peaks. For `2 < t < 5` the tail uses digits at most 4.
  A nested compact family of nearly centered words then attains `t` in
  the Markov spectrum.

The numerical reference used to choose the finite data is
[`earlier-maximal-gap.mjs`](https://github.com/K-Yamada-2002/Berstein/blob/083669d57547acfb40c0aeb1a02b257acd90ace1/research/2026-11-23-right-of-452/earlier-maximal-gap.mjs).
The file SHA-256 is `c3ca7623e97197f1d36dc3307576520099d39293573d54f2d7d65afe7e0243ed`.
Neither it nor its output enters the Lean theorem. There is no external
binary certificate, compiler evaluation, or unverified IO at the proof
boundary. All finite proof decisions use `decide +kernel`. Mutation controls
include an omitted surviving root, an invalid ban, an incorrect period
digit, and a phase error at the splice.

## Reproduce

From a checkout of this draft and its pinned upstream submodule, with the
Lean 4.32.1 binary and a Lake project containing the Mathlib cache:

```sh
bash research/2026-11-27-lean-mixed39/right-gap-kernel/verify-gap.sh \
  upstream /path/to/cached-lake-project /path/to/lean
```

The script rebuilds the upstream proof dependencies from pinned source
`3d149dc34f94e67fee0bd2a9a51642a9ba8fd537` without modifying that checkout,
using an import-only `HallRay.Basic` overlay. It checks Mathlib
`520045ab14e26149ee970e2e617ca04b09bde5d6` and Lean
`f054605aea4b840552cca2e725580bffd1e1b704`, and rebuilds the existing
Perron modules from this enclosing draft. See [the build receipt](verification.txt)
for the axiom audit (`propext`, `Classical.choice`, `Quot.sound` only).
