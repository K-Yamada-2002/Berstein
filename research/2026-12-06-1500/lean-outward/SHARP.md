# Exact #52 endpoint, in the same Lean verifier

The acceptance implication `OutwardGuard.sharp_both_sound` covers
`[γ, 4.37347684]` in the ternary Markov spectrum and classical Lagrange spectrum.
Here `γ = 1345911311/615483554 − √10/446326 + 6√252590/1379`.
This is the exact lower endpoint of the *certified range of this
construction*, not a claim about the true component endpoint.
`three_releases_sound` joins it to R7 and W13 and reaches
`4.373676789` when all three checker inputs are accepted.

* `OutwardSharpAlgebra` identifies the larger exceptional height
  with that radical and orders the two periodic heights using
  directed rational comparisons. The exact threshold used for
  the finite table is slightly below γ.
* `OutwardSharpTree/Cases` checks all 36 near positions and both
  directions of the bulk case. The latter has precisely the two
  **allowed exception patterns**; it does not claim either occurs
  for any particular infinite pair. `OutwardSharpGreedy/Lex/Windows/Arms`
  checks the lexicographic improvements and rules them out
  before crossing the mark. The required inward motifs (33, 23121)
  force the first disagreement while the applicable directional ban
  is still valid. `noncentral_sharper` is an all-position inequality
  for both rooted arms; outside the examined window no whole-tail ban
  across the mark is assumed.
* `OutwardGrowingGeom/Arms/Match/Perron` gives the one-sided
  construction with **growing** runs of the digit 2 as separators. Any late fixed-size
  window can be compared with a legal rooted reference, even at a join.
  The reference can have the opposite arm truncated and legally padded.
  This yields limsup exactly equal to the marked height and then the
  classical irrational approximation constant via #40.
* The enlarged physical entry is the same chart 3389/bin -3/type 15
  and the exact same graph and bitmap as #51. The actual Lean atlas
  check accepts the root down to the rational test floor, and rejects
  erasing the root bit. `sharp-atlas.log` records the execution.
  Root, ratio cache and atlas acceptance still do not themselves check
  all 4,167,714 successor rows. A global compiled replay is tracked
  separately from these kernel implications.

The accompanying `sharp-axioms.txt` is an audit from the pinned
Lean/Mathlib setup. Rebuild the base modules as in [OUTWARD-LEAN.md](OUTWARD-LEAN.md),
then run `verify-sharp-lean.sh` with that same environment. For an actual
atlas replay supply the prepared `candidate.dat`, `atlas.dat` and
`adopted.bin` paths as the three arguments. The script compares the
generated finite sharp trees and splice indexing source before building.
No registry, numerical graph, main or upstream edit; no axioms beyond
propext, Classical.choice and Quot.sound.
