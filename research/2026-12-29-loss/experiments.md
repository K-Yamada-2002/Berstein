# Reproduction and scope

29 December 2026 UTC. Berstein `443542328f41d41fa0f630e4a5a6fd294cac20e4`.
Pinned `upstream` at `3d149dc34f94e67fee0bd2a9a51642a9ba8fd537`
remained read-only. Standard Python 3.12.2. The exponent tests
are independent of the concurrent ordinary interval scan.

```sh
set -eo pipefail
d=research/2026-12-29-loss
(ulimit -t 86; python3 -BS "$d/rate.py") | cmp - "$d/rates.json"
```

The [calculation](rate.py) covers the graph, two bounds at each of
two values, and two polynomial sign checks per bound. It uses
[the two common charts](../2026-12-28-double-430/common.py) and
[the alternate residual formula](../2026-12-28-rational-variation/residual.py)
with the new estimates for the exponent and identity actions in
[rates.md](rates.md). For $\alpha$ divide twice the lower $s$
bound by the upper $\delta$ bound and subtract one. Reverse the
endpoints for the upper bound. The $\delta$ bounds are collected
[in the input note](../2026-12-29-tangencies/pasts.md).
The integer calculations do not check the proofs with quantifiers
over arbitrary shifts or lengths.

Local single-process calculation record. CPU seconds are user
and system time versus the per-process bound. The short discovery
scripts under `work/loss` are not needed in replay.

* From the root, `python3 -BS - "$d" work/loss`, calling `data`
  for the two elements of `BOUNDS` and saving the rows as `41`
  and `43`. Initial reduction before the binary check,
  2.20+.03/9. For floating-point localization,
  `python3 -B work/loss/try.py` and `python3 -B work/loss/end.py`,
  .26+.05/6 and .43+.02/6. Use Chebyshev interpolation with
  $m+1$ nodes on $[.2,.8]$ for $m=9,15$ respectively, adding
  $.22$ times the input to the image and normalizing to mean one.
  Inspect the minimum and maximum image to input ratio before
  shifting. Caps 512 and 2,000, stop at spread $2\cdot10^{-11}$.
  The second run reached 1,648 and 398 for 4.1 and 4.3.
* The initial `test(rows,F(".65089529"),F(".48646015"),1,1470)`
  at $m=17$ failed to certify row 5, 7.63+.04/16. No negative
  inference. Increase to $m=22$. The four tests without the
  second expansion passed, 47.84+.13/72. The final calculation
  with both expansions and binary pruning checks took 48.59+.13/86,
  exit zero. The chart has period two in both cases and 387 or
  1,459 vertices after pruning nonbinary continuations.
  The final data are in `rates.json`.
  The command above then reproduced those bytes, 48.08+.12/86.

The remaining issues include whether the logarithmic difference
in the graph bounds can be removed, and how to use an efficient
finite presentation to close a stable interval at a lower height.
