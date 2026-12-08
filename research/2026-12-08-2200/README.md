# 2026-12-08: thin sums with full dimension, and exact checks near the frontier

**No new interval or classical gap is certified here.** The contiguous
component from 4.52 remains certified down to the exact B19/B18 value
g = 4.3734732412620088787… on main (#58 and #59).

## Short words around 4.1: dimension does not resolve the cover

Use the 23 short-word profiles and physical roots from the afternoon
[screen](../2026-12-08-1500/FOLLOWUP.md). These are 23 specified root
pairs, not all choices for the 23 languages and not all Markov witnesses.

* For each pair, explicit finite-cylinder gaps show that the product
  of the two rooted Newhouse thicknesses is less than 0.165. The
  independent BigInt check generates all legal cylinders of the
  witness length, checks adjacency in alternating CF order, and
  verifies directed integer inequalities. It uses a 90-digit tail
  bracket with residual [0,1]. For a gap, the two adjacent bridges
  in any presentation are at most the distances from the respective
  gap endpoints to the outside of the entire rooted hull. Dividing
  the smaller distance by the gap bounds thickness from above.
  Optimum fixed-block splittings of lengths 1, 2 and 3 also give no
  positive thickness-product test. The explicit upper witnesses, not
  just the failing lower bounds, rule out the thickness-product
  condition for the specified full rooted pairs; do not apply that
  rejection to arbitrary sub-Cantor sets or other roots.
* Both rooted tail sets in all 23 profiles have Hausdorff dimension
  **greater than 1001/2000**, independently checked. This does not
  follow from the number of allowed words alone.
* In **22** profiles, explicit further cylinders give a compact
  subset of Hausdorff dimension 1 in M **inside**
  (4.099995, 4.100005). In the remaining selected root (rank 21,
  bans 131, 23, 32, 333; arms 121 / 211), the whole observation
  window is omitted by the rooted sum. An independent [0,1]
  outer tree excludes it in 67 nodes. It is not a classical gap.
* Six of seven targeted profiles give dimension-1 subsets of M
  **inside** (4.099999999, 4.100000001). The exception is rank 0,
  whose selected root 121 / 211 previously had a verified
  restricted hole containing that smaller window. The same
  rank-zero root does give a dimension-1 subset in the wider
  window, strictly on the other side of that hole. Dimension 1
  near a hole therefore does not supply an interval, or even
  membership of the rounded value 4.1.

### Dimension certificate

Set J = [1/4,4/5]. The digits 1, 2, 3 take J into itself and their
images are pairwise disjoint. For a word with lower continuant row
(c,d), its map on J has lower Lipschitz bound (d+4c/5)^(-2).
Each allowed block of length 2 or 3 contributes a rational number
rounded downward from 5/(5d+4c) to its directed transition. The
independent verifier enumerates the actual words on the suffix
graph and checks that the resulting weighted matrix, multiplied
by a positive integer vector, exceeds (200/199) times that vector
in every coordinate of the selected recurrent component. The
inequality (5/19)^6 > (199/200)^2000 gives a lower bound for the
factor at exponent 1001/2000 rather than 1/2. Each chosen physical
prefix can reach the selected component. For each of the 28 pairs
of actual small windows we additionally verify a strict unit lower
sum for equal-length return words at the claimed state, using a
diagonal entry of an integer matrix power. This produces finite
prefix-free complete return alphabets without listing every word.

For clarity, if the sum of the s powers of lower Lipschitz
bounds of disjoint return maps is greater than one, give each
cylinder a probability proportional to that power of its
map's lower bound. A word has mass at most the product of those
powers, which is at most a constant times the s power of its
actual diameter. Stop cylinders at length r. The finitely many
maps give a uniform child-to-parent lower diameter ratio:
continued-fraction prefix maps have uniformly bounded distortion
on J (their denominator ratios have c/d ≤ 1). Disjoint stopped
hulls all have length at least a fixed multiple of r, so an
r-ball meets only a uniformly bounded number. The mass bound
gives dimension ≥ s, and strictness in the finite inequality
also allows a slightly larger s. A prefix map is bi-Lipschitz on
J, and its smooth conjugacy preserves the non-essentially-affine
property of the return Cantor set. Moreira’s arithmetic-sum
dimension theorem and Proposition 1 for complete Gauss–Cantor
sets now give dimension 1 for the sum of the two actual tail
subsets ([Annals, 2018, §§2–3](https://annals.math.princeton.edu/wp-content/uploads/annals-v188-n1-p03-p.pdf#page=6)).
Recorded one-mark guards are below the target windows, and both
prefixes extend the checked starting arms. Thus each of these
sums realizes actual Markov values. We do not infer interior,
positive Lebesgue measure, or Lagrange membership from dimension.

## Just below the g frontier: binary tails provide both M and L

For each of the three previously considered extra bans
1213111312, 1311131212, and 3121212131, the strict all-position
guard is reproduced on its fixed 11133 / 12132 entry. In a
window from approximately 1e-10 to 2e-9 above its own exact
guard, and in the common window (4.373473230, 4.373473232)
strictly below g, an independent rational audit finds finite
outward prefixes ending in 22. The whole central hull of each
chosen pair sits strictly inside the requested window. The six
hulls, words and exact cap comparisons are recorded. These
are **not intervals of realized values**: they enclose the sums
of actual binary tails, which have dimension 1.

All these forbidden words contain a 3 and none contains 22.
Once the recorded legal prefix ends with 22, every binary tail
can follow it: a forbidden word entering the tail from before
the separator would contain 22. The eight length-three binary
return words give a certified strict lower weight at exponent
1001/2000, so the same dimension theorem applies. Lagrange
membership also follows here: repeat longer truncations of
the two-sided sequence, joining them within their binary
portions. In a fixed-radius view, any joining window has
only digits 1 and 2, so has local height at most 18/5 if
continued with arbitrary ternary tails, below the mark.
Away from joins the local windows are those of the original
sequence; the uniform continued-fraction approximation error
vanishes as the observation radius increases. The periodic
maxima converge to the marked height, and closedness of L
gives the claim. This does not decide any interval between
those subsets or either true endpoint of the main component.

## Reproduction

From this directory run `bash run-exact.sh NEW_EMPTY_DIRECTORY`.
The scripts use Python 3 and Node.js and the existing afternoon
marked-guard checker; all acceptance comparisons are rational
or BigInt, not floating thresholds.

## Independent loss-chain check on the narrow binary entrance

Inside the rank-22 binary-tail hull near 4.1, we also tried a depth-six
successor menu (including the standard balanced pairs), with the
same continuous coordinate as the stock checker. When building the
atlas from rank 22 literally, the isolated period-3 component has
zero width; the independent atlas rejects that unsupported V1 chart.
Both actual arms are binary anyway, so it is equivalent for this
root to build the atlas with the single ban 3. The long menu
needed 32-bit move IDs in the *finder*; the exact C++ checker
was left unchanged. The initial physical entrance is accepted.

The finder discarded three of the 18 demanded atoms. This result
does not rely on the finder: we replayed a 295-atom loss sequence
using the frozen stock verifier, with only a different top-level
driver. For each requested deletion, pose just that atom as a
parent against the then-current whole child mask. Remove it only
if the stock checker reports an uncovered band, and reconstruct
the union-of-atomic-bands bits for the changed child cell. All
295 deletions were independently accepted, including demanded
indices 349525, 349526, and 349527. This certifies the sequence of rejected checks in the explicitly
stated inputs and reproduces the failure of that pruning path.
A stock rejection is not by itself an exclusion of every possible
witness or even a proof of monotonicity of all the rounded
acceptance tests under arbitrary re-masking. The separate outer
calculation in [the addendum](ADDENDUM.md) supplies the true
restricted missing interval for this physical entrance.

Replay with `bash run-depth6-loss.sh MAIN_CHECKOUT NEW_WORK_DIRECTORY`.
The verifier source, candidate, seed and demand must match the
recorded hashes. The finder and its floating priorities are not
used in replay.
