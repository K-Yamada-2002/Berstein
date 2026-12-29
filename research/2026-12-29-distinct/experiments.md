# Inputs, trials, replay

29 December 2026 UTC, branch `codex/berstein-20261228`, source
`ede4ef3cd17c6f40e301da9f65bdbe7958a4f490`. Pinned upstream
`3d149dc34f94e67fee0bd2a9a51642a9ba8fd537` unchanged.
Python 3.12.2, ordinary local CPU. Times are approximate user
plus system seconds, followed by the per-run CPU ceiling in
seconds. We use an independent script for the finite checks
here. It imports previous arithmetic and graph definitions.
The inputs are fixed in the script. No rank data or table
construction is required for this replay.

```sh
set -eo pipefail
sv=research/2026-12-29-distinct
(ulimit -t 9; time python3 -BS "$sv/distinct.py" | cmp "$sv/verification.json" -)
shasum -a256 "$sv/verification.json"
```

## Development

* The first version checked the two shears and counts of
  exceptional columns for primes 2 through 17, as well as
  all three ordinary seams on the simple graph at $E_{11}$
  (.57+.03/9). The sum bound $119/120$ is analytical.
  An exploratory script importing this as `check` hit a module
  name collision (.05+.01/7). Renamed the local module.
* To choose an example, propagate the interval $[1/4,4/5]$
  backwards for nine edges at each state, taking hulls. Start
  with states 32 and 1 following `1231` and `111111`. Reject
  a pair if the central hull excludes the target. Otherwise
  try cutting the wider arm by all next digits first.
  When both widths are below $10^{-40}$, take the fixed exits
  to 16. Use the first success, with a 20,000-call ceiling,
  including orientation changes. Test all nonempty binary
  middle words of length at most seven, length then lexicographic
  order, for (2), initially with four 2s on each side of the
  middle word. The square-root inputs for $E_{11}$ used integer
  floors on a $10^{-86}$ grid. Observations for choosing a word
  were as follows. Rounded competitor tests at this stage were
  exploratory.

|target|calls|middle|time|
|---|---:|---|---|
|$E_{11}+2\cdot10^{-36}$|313|`11`|.53+.02/7|
|$E_{11}-2\cdot10^{-36}$|315|`21`|.53+.02/6|
|4.311|334|`21`|.53+.02/6|
|4.31084|326|`1`|.53+.03/6|
|4.31135|304|`2`|.56+.03/6|

* Repeated the second target with 40 twos on each side of
  the middle and kept `21` (.54+.03/6). The direct verification
  uses the displayed arms themselves. It tested arbitrary exterior
  bounds for competitors at both kinds of seam, the graph paths,
  a $10^{-180}$ grid for the surds, the height square, denominators,
  dimension and separation bounds (1.02+.02/8).
* Enumerated binary words starting at length zero and ending
  after the first length with successes of both parities, with
  a length limit 14 for $41/10,43/10$ (.08+.03/4 and replay
  .08+.02/4). At $31/7$ first tried symmetry alone through
  length 12 (.09+.02/4). Two combined imports failed due
  to ambiguous module resolution and missing dependencies
  (.08+.02/6, .07+.02/6). Using the transpose graph module
  alone with limit 14 also checked the crossing bans
  (.05+.01/6). The final version loads the finite guard
  definition from the steep calculation by explicit path.
* Final `distinct.py` including symmetry and guard checks gave
  the saved output (1.11+.03/8). Only the symmetric join data
  were added to the earlier direct verification output.
  Byte replay succeeded (1.03+.03/9), SHA-256
  `ef4464fdce3c1545cd1a427a38ce7d805f9e83d6f0ef519d20d27c5ea4228979`.

## Scope

The counting estimates are analytical proof proposals using the
linked renewal, projection, expansion and marked-fiber inputs.
They are not machine proofs. The example below $E_{11}$ uses
direct finite bounds. This work has no implication of interval
closure from finite samples. A question left open is whether
there is any open subinterval of the conjectured range in
which the count of distinct primitive maxima has upper growth
exponent below $.08$. Another is the sharp approximation
exponent at Lebesgue almost every spectral height.
