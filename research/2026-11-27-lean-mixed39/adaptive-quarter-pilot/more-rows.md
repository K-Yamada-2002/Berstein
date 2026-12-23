# More than one row: language and equal-anchor transport

Frozen numerical source: `2f55605b49905f87ae8c56c715b756746de44a31`.
Run the amended `replay-witness.sh` and `verify-lean.sh` as in the
main README. The former regenerates the numerical graph and rechecks
the packed mask hash; the latter uses only the checked excerpts and
explicit Lean definitions. The hashes and excerpt extraction are
outside the kernel.

## Exact language of the shape chart

`AdaptiveLanguage.lean` certifies the 56 vertices × three digits,
including that every legal symbolic target is actually present, not
just that edges with known target vertices were listed. The semantic
invariant says that a proper forbidden-word prefix is a suffix of
the true history exactly when it is a suffix of the stored context.
A forbidden infix created by appending a digit must end there.
`AdaptiveLanguageBinding.lean` now proves both directions for all
infinite ternary continuations of each literal sampled root. Their
greedy anchors therefore bound the actual seven-ban tails, rather
than merely tails assumed to be paths in a supplied graph. This
also gives the finite continuation implication for every checked
step from a correctly labelled history. The mutant continuation
`313` after the prior state-0 word is rejected.

## Second nonempty physical row: g517 / bin −120 / atom 45

The selected witness is the real pair of one-digit moves `1 / 1`
from (9,13) to (10,0). Each parent state has only digit 1 legal.
The continuation anchors and outer endpoints agree after the prefix:
the resulting absolute child atom is the same interval as the parent
atom. The normalized multiplier is positive and equal on both sides:
at an anchor the formula reduces to the squared inverse continuant
denominator, which here is `(1+y)^(-2)` on both sides with exactly the
same infinite tail y. The equality uses no C++ tag or rounded equality.
The fixed literal prefixes `111111121112131 / 111113221213111`
reach the two states, avoid the bans, have physical ratio in bin −120,
and make the physical atom nonempty. Lean checks the reindexing and
accepted child bit at byte offset 694680. A shifted anchor rejects.
This does not yet establish equality for every algebraic tag in the C++
graph: some may have different denominators and need a quadratic identity.

## Typed spine admission

For row g175 / bin −43 / atom 2, Lean checks the first hop
`132 / 112` from (3,7) to (19,2): each word is legal, and all digits
but its last agree with the checked oriented greedy anchor path.
The sign of the orientation is read from the checked chart label.
A wrong prefix rejects. This is the spine's admission, not a proof
of its derivative, overlaps, or successor masks. The old C++ checker
replayed the ordinary g9 row and both hops of g175; neither whole
row was claimed in Lean. See `more-rows.txt` for the pinned output.

## Actual cylinder contraction

`AdaptiveProgress.lean` ties the existing upstream contraction idea
to the literal matrix convention used here. The continuant denominator
dominates half the prefix length. Strict progress (at least one
digit appended in total per hop) plus the full adaptive ratio chart
forces both denominators to infinity, even when a single hop extends
only one arm. The custom matrix calculation bounds the absolute width
of each continued-fraction cylinder by four times its anchor scale.
Hence `adaptive_cylinder_shrinks` gives a uniform paired-width bound
tending to zero for every path with those hypotheses. This does not
assert that a globally closed certificate produces such a path.

## Scope

Two actual local coverage steps now have kernel proofs, but we have
not established recursive closure for the full mask table, noncentral
Perron bounds, the special center and connecting words, or a new spectral interval. The next useful ordinary row is g9;
the spine transport still needs overlaps and child ratios. Continue
towards a small end-to-end recurrent certificate instead of counting
local rows as interval coverage.
