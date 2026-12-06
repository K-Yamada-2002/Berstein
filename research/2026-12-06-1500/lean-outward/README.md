# Kernel pilot for the 14-digit outward guard

This supplement targets the single outward word `13111312121213`
at rational cap 4.37347670336. It reuses the pinned PR #40 compact
guard tree and upstream continued-fraction packages; it does not
alter the published Lean theorem for the older seven-word R7
profile. Compile the sources within the same Lean 4.32.1 / Mathlib
environment as the pinned PR #40 head `218f560ac59d60e63b36149355e6cfefd6336e5d`,
with this directory and the #40 modules on `LEAN_PATH`:

```sh
python3 emit.py
for f in OutwardGuard OutwardCases OutwardAll OutwardRooted OutwardPoint OutwardPointExact; do
  lean -DautoImplicit=false -o "$f.olean" "$f.lean"
done
```

The finite checker applies the reversed forbidden-word list only on
the chronological left. It uses the ordinary outward list on the
right, splits at the mark, and makes no whole-window assumption
when crossing it. The two bulk and 40 near cases reduce in the
kernel. The independent release checks used radius 25; this separate
kernel pilot verifies the same cap at radius 20 with compatible
guard windows. The noncentral bound and its extension to *any*
pair of legal rooted ternary arms realizing a marked value are
proved separately. The proof does not require that the two outward
languages be reflection invariant.

`OutwardPoint` tests the analytic bridge on one value via repeated
2 tails. No successor-table replay in Lean, no unconditional interval
theorem, and no mixed-seam or classical Lagrange port is claimed
here. Use the existing separate W13 replay and classical Perron
bridge as the next scheduled formalization priorities.

The sample is exactly `(9790328964773537-191667487 sqrt(2))/2238568810877567` in M.
The checked declarations depend only on propext, Classical.choice and Quot.sound.
