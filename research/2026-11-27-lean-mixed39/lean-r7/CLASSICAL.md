# From the Perron witness to the classical Lagrange spectrum

The original checker outputs a one-sided ternary Perron witness. The
new Lean modules prove that a bounded-digit witness with Perron limsup
t > 2 gives a classical rational-approximation Lagrange value. They do
not change the numerical search, any certificate, the interval registry,
or the pinned upstream.

- `PerronArithmetic` uses the pinned Möbius/cylinder identities, proves
  that the continuants give the reduced rational denominator and that the
  backward tail is the ratio of consecutive continuant denominators, and
  proves the exact formula
  `q_n² * |x - p_n/q_n| = 1 / oneSidedHeight(stream,n)`.
- `PerronClassical` identifies these rationals with Mathlib's
  `Real.convergent`. At thresholds above 2, Mathlib's Legendre theorem
  excludes any other reduced rational approximation. Frequencies and
  eventual inequalities for the Perron heights then prove that t is the
  least upper bound of the positive approximation thresholds, with an
  actual irrational witness. The bridge can use any finite bound on the
  digits, not just 3.
- `PerronDefinitions` proves equivalence of the unbounded-denominator
  formulation to infinitely many distinct reduced rational approximants.
- `PerronReceipts` composes the bridge with both existing checker
  soundness theorems, retaining the explicit ternary Markov witnesses.
  In particular on acceptance of **both** certificates
  `two_releases_classical_sound` gives
  `[4.373476835167, 4.373676789] ⊆ M₃ ∩ L`,
  where L has the classical approximation definition. The irrational L
  witness is built from the original ternary stream. This is not the
  formalization of the whole connected component containing 4.52.
- The new theorem audits list only `propext`, `Classical.choice`,
  and `Quot.sound`. No external computation axiom or `sorry` is used.
  Acceptance of large frozen input files, where independently reported,
  is an executed checker result, not a kernel reduction of all rows.

Rebuild with Lean 4.32.1 at `f054605aea4b840552cca2e725580bffd1e1b704` and
Mathlib at `520045ab14e26149ee970e2e617ca04b09bde5d6`. Retain a
`R7_WORKDIR` from `verify-r7-lean.sh`, run `verify-w13-semantic.sh` in
the same environment, then run `verify-classical.sh`. The latter only
rebuilds the analytic bridge and acceptance implications, not all rows.
The distinct `verify-w13-full.sh` is a complete compiled replay of the
published W13 bitmap, with independent shard/bitmap accounting. It does
not assert that an unfinished individual run completed the table.
