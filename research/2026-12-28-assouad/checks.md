# Checks, inputs and remaining questions

Working tree at `e90834243b23bb35816649fbc1a32cbbe8d0729c`,
28 December 2026, with upstream
`3d149dc34f94e67fee0bd2a9a51642a9ba8fd537` unchanged.
These are proofs on paper using existing exact estimates, plus
a small rational check and a replay. No assertion about a
specific positive-width gap follows. No interval is added to
the registry by this work.

## Inputs

* The [Markov endpoint theorem](../../theory/verified/gap-endpoint-fibers.md)
  and [uniform grid sums](../../theory/verified/grid-pressure.md)
  at `979ae5a449909fff4ded937a7dda52dad7570300`. The finite table
  of predictors in the former is an existence statement.
  In the localized proof the word used to select a predictor
  may be shifted by any initial cut length.
* The [component criterion](../2026-12-28-components/support.md)
  and [past-dependent pressure calculation](../2026-12-28-components/refinement.md)
  as of `b2b87a417ff6d6dd72b8eaeae9ae219cec717535`.
  We use only the first two rows of `prune.json`, at
  $[4.115,4.2171]$ and dimension exponent .06. The suffix
  bound is 11, the horizon at most 10, the extremum test length
  at most $17+7=24$, the unit $10^{35}$ and the additional
  height margin $10^{-17}$. The argument also uses the .679
  ceiling of `ceiling.json` for ternary paths below 4.218.
* The [separator menus](../2026-12-28-crossings/separators.md)
  at `ca4242397d86a98c8e5ee952526a384853648e40` and
  [bands with independent inspection](../2026-12-28-bands/README.md#replay)
  at `fc56adec37e9cfc4bdd098616e43efd81accc111`. The distinction
  between a limiting and a finite separator matters at equality.
  The preceding records give both the commands and all parameters
  for these already completed inspections.

## Arithmetic

Commands from the repository root, Python 3.12.2, assertions enabled.

```sh
set -eo pipefail
d=research/2026-12-28-assouad
m=research/2026-12-28-components
s=research/2026-12-28-crossings
python3 -BS "$d/constants.py"
python3 -BS "$d/constants.py" --replay
python3 -BS "$s/cuts.py" | diff -u "$s/cuts.json" -
python3 -BS "$m/ceiling.py" | diff -u "$m/ceiling.json" -
```

The first command checks exact constants in the comparisons of
heights, reads the two recorded pressure bounds, and checks the
slack after replacing .06 by .05999999. In the two-cut argument
the one-step decreases, before adding the old error, are at
least $5r/8$ and $2863r/3600$ respectively. The digit gap is
$9/182$. The bound for the weight sum is
$1999992583/2000000000$ and that for the relaxed sum is
$1999992583/1999997960$. We used $3(1+2h)$ in the grouping
argument to leave enough points for two parts each strictly
larger than $1+2h$, including odd group sizes.

All four commands finished with exit status 0. The replay used
a single local process with CPU limit 315 seconds and took
184.55 user and 1.57 system seconds. It reproduced both rows in
full, including all 68,457,658 search visits across 4,951 leaves.
It reuses the earlier pressure code. The two other script outputs
also matched their stored versions exactly. These are checks of
the numerical inputs to the proofs. They do not formalize the
dynamical, covering or dimension arguments.

## Remaining issues

* Can one bound the number of cut-free paths by a subpower
  throughout the middle without assuming the ordered exits?
* Does the change on the right of every right endpoint in $S$
  admit a lower bound comparable to $r^{2d(t)}$, or can the
  connecting segments to the principal component cause larger
  losses? The matching lower estimate proved here uses a frozen
  component on the other type of endpoint.
* The current estimates are compatible with an actual gap.
  To settle Berstein by this route it would suffice to prove
  that the approximate centered sets violate the relevant
  one-sided bounds at each potential left endpoint. Neither the
  local upper bounds nor the exact power in the dimension law
  supplies that contradiction.
