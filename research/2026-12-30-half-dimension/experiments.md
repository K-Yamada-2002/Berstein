# Local record, 30 December 2026 (UTC)

Base `3ef5164734b67a055364158f544887b1540ae5b3`, unchanged
`upstream` at `3d149dc34f94e67fee0bd2a9a51642a9ba8fd537`.
The pressure iteration builds on the [rational variation
calculation](../2026-12-28-rational-variation/polynomial.py).
No data or bound from another experiment is required for replay.
These are separate short local runs with a single process each.
Times below are approximate user plus system CPU seconds per command
where timed. Slashes give `ulimit -t` caps.

## Locating the change

The following diagnostics, run under `work/half-dimension`, merely
suggested inputs. In particular no sign, stopping decision, or
numerical convergence from them is a hypothesis. The retained
programs regenerate the words and prove both signs from scratch.

* `python3 -BS cut.py 3.3343845 52` (0.38+0.02 / 8) gave 225
  and 241 bans with 5,654 and 6,165 prefix states. The single
  cyclic components used 4,451 and 4,640 vertices. Varying depth
  from 20 to 56 by fours in the same outer-size check cost
  0.92+0.01 / 9.
* Single-threaded NumPy (`OPENBLAS_NUM_THREADS=OMP_NUM_THREADS=VECLIB_MAXIMUM_THREADS=1`
  in the sense of three separate assignments), `python3 -B fit.py 26
  3.334384009 3.3343845 3.3343849341`, degree 14 and at most 300
  normalized iterations, cost 0.13+0.03 / 12. With the same
  environment, `find.py 3.3343845 3.3343849341 29 57 32 16`
  tested the midpoint of the current bracket, adding four digits
  if the two witnesses were inconclusive. The first version reversed
  the bisection direction (1.33+0.04 / 23, discarded). Corrected
  run 14.43+0.13 / 28, reaching depth 53. The new bracket was
  probed at depth 54 at `3.33438460785264` (0.04+0.00 / 4) and a
  further size check near `3.33438460785265` used depths
  55, 60, 64, 68, 72, 76 and 80.
* First exact residual tests with `python3 -BS power.py t 53 s 19
  92 84`, using ordered triples (cap, side, CPU), were
  (3.33438460785264, 0, 15.90+0.07 / 32) and (3.33438460785266,
  1, 15.75+0.08 / 32). All signed coefficients positive, on
  5,965 and 5,865 reduced states. The two inputs were superseded.
* `boost.py 59 23 3.33438460785264 3.33438460785265 3.33438460785266`,
  3.29+0.07 / 24. Here a 96-bit fixed-point truncated residual of
  a floating vector is propagated for 88 more steps and divided by
  the corresponding mean without differencing.
  `refine.py 3.33438460785265 3.33438460785266 -6e-15 1.027e-13
  60 76 11 24` used these estimates in clipped secant steps, raising
  depth in fives on mixed signs, thus reaching 80 on the last two
  probes (23.33+0.32 / 38). Final sign estimates at depth 82,
  degree 29 via `boost.py 82 29` with arguments
  `3.334384607852650644303`, `3.334384607852650644304`,
  `3.334384607852650644305` and `3.33438460785265064431`,
  cost 14.03+0.21 / 35.
* The final two caps and depth 82 passed the height and graph
  checks in [language.py](language.py), 4.57+0.02 / 18. The
  difference between the height bound and the respective cap
  is about $+2.45\cdot10^{-25}$ and $-3.42\cdot10^{-24}$.
  The exact fractions in the reports are used instead.

## Replay

From the repository root, the following uses only the standard
library. Use an empty output directory for the two transient files
(about 11 MiB each). They can be generated separately before the
second check. No precomputed graph or floating-point data is read
by [verify.py](verify.py).

```sh
set -e
d=research/2026-12-30-half-dimension
out=work/half-dimension
mkdir -p "$out"
for side in outer inner
do
  (ulimit -t 240
   /usr/bin/time -p python3 -BS "$d/verify.py" "$side" "$out" > "$out/$side.json")
  cmp "$out/$side.json" "$d/$side.json"
done
(ulimit -t 65
 /usr/bin/time -p python3 -BS "$d/audit.py" "$out" > "$out/audit.json")
cmp "$out/audit.json" "$d/audit.json"
(ulimit -t 9
 /usr/bin/time -p python3 -BS "$d/negative.py" "$out")
```

* Outer, 161.76+0.61 / 240 and inner, 164.21+0.81 / 240.
  Depth 82, degree 29, 132 truncated iterations with 103
  fractional bits for the proposal. Both exact sign checks
  completed. Inputs, dimensions of the finite checks, raw minima,
  height bounds and SHA-256 of each word list, graph and
  vector are in [outer.json](outer.json) and [inner.json](inner.json).
* Independent reconstruction and Taylor test at order 84
  completed in 18.74+0.15 / 65. Both scaled minima are positive
  in [audit.json](audit.json).
* Thirteen damaged examples were rejected, first inline
  (0.47+0.05 / 9), then in [negative.py](negative.py)
  (0.43+0.03 / 9). Bad inputs include an unjustified ban,
  a missing vertex's outgoing transitions, the unrestricted
  binary graph, inverted signs and a zero constant term.

The two open issues are whether there is a plateau at one half
and how to pass from dimension to open sets of simultaneous
contacts in the Berstein range. Neither is settled by the signs.
