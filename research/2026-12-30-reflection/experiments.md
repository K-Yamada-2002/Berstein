# Record and reproduction

30 December 2026 UTC. Base `3f01b9a701ab1d70470953ab11d536ca030edd75`,
unchanged upstream pin `3d149dc34f94e67fee0bd2a9a51642a9ba8fd537`.
Local, single-process tests. Times below are user plus system CPU
seconds with a per-process cap. No interval registry or figure
changes.

## Inputs

* The [moving-ceiling reduction](../2026-12-28-parity/table.md)
  proves the implication to the 334 intervals, with $\epsilon=10^{-4}$
  and scaling $2^{60}$. Its [checks](../2026-12-28-parity/checks.md)
  include table generation. Verified the table SHA-256
  `53a138c3194d4f9d3dfa9561b2e03803b16ac802ab063e914cce3a73c0a249d4`.
  Replayed `python3 -BS research/2026-12-28-parity/arithmetic.py`
  (0.07+0.00/6), obtaining 390 overlapping same-field pairs,
  18 rows after the norm test and the same four right-end windows.
* The two tied orbits use the previous
  [departure test](../2026-12-28-departures/README.md#replay).
  The complete period enumeration through length 16 is not part
  of this run. We use its theorem only for periods 3 and 8.
  The [graph and support bounds](../2026-12-28-components/support.md),
  [exceptional dimensions](../2026-12-28-split-bounds/README.md),
  [upper interval](../2026-12-28-period-cap/README.md) and
  [mesh](../2026-12-28-mesh/README.md) are also previous results.

## Preliminary calculations

These discovery runs used `python3 -BS` with paths to the earlier
arithmetic, period and directed-rounding scripts, and
`work/reflection`. Temporary scripts are not dependencies of the
proof.

* Rotation counts on [fifteen examples](../2026-12-28-conjugates/examples.md)
  (0.02+0.01/4) and the 334 periods (0.00+0.00/4 twice)
  gave 202 rows with first reflection shift odd, three even and
  129 without reflection. The three even shifts include a repeated
  odd period.
* `quick.py` (0.08+0.01/7) tested possible departures through
  ten digits in each direction and sign on the 18 norm survivors.
  `best.py` compared lower bounds and padded upper trials through
  depth 16 (0.12+0.01/10) then depth 22 (0.09+0.01/7, recorded
  prefixes in `UP`). No optimality of these trials is assumed.
* On all rows, depth eight in the lowering direction (0.42+0.02/7)
  left the three tied cases without this short certificate.
  The first exact version of `checks.py` used one changed digit
  followed by 3s on the 331 other rows (0.11+0.02/12,
  0.10+0.00/9, 0.10+0.00/4). A separate test of 2s in both
  directions passed directly for all 331 (0.05+0.01/7).
  Period heights were also listed (0.03+0.00/4). The all-2
  cuts and strict individual bounds replace the initial check.

## Final checks

Run the [three commands](README.md#検算) in order.

* `checks.py` passed and produced byte-identical output twice
  (0.11+0.01/6, 0.11+0.00/6). The first section of [ends.txt](ends.txt)
  is explained in the [termination proof](padded.md). The second
  section gives period, lower and upper ticks in units $10^{-12}$
  for $b$, and node counts of the extra [entrance test](rational.md)
  if used. A lower tick larger than the upper tick rules out the
  row under the stated assumptions. SHA-256 of the output is
  `122f4b134ecfbc384786b4c2007c2646a8eb2f267805431e2c50071b21b8409a`.
* The first version of the independent `radicals.py` used
  $\sqrt2$ for the complete all-2 quotient and stopped at a sign
  assertion (0.01+0.01/6). With the correct $1+\sqrt2$ it passed
  (0.05+0.00/6) on 331 periods, 662 cuts, 8,704 positions.
  [The formula](padded.md#direct-cuts-in-both-directions-at-331-periods)
  also specifies the calculation without code.
* `examples_check.py` (0.02+0.01/5) checks both oriented
  reflection shifts, a mutual shift if applicable and both
  conjugate signs. The last two columns are positive for
  `rank1`, the periodic case, negative for all fourteen
  nonperiodic cases. These calculations illustrate the
  [sign rule](signs.md). The rule itself is analytical.

Whether an actual rational left endpoint can use any of the six
remaining periods is open. No conclusion excluding a gap without
the limsup assumptions follows from the finite tests.
