# Mixed active/literal suffix protection (conditional construction principle)

The current rank repair treats an outstanding forbidden suffix as
entirely active. In particular the rule "remaining length >= rank,
therefore automatically impossible" and strict rank descent for a
proper-prefix match rely on that assumption. Extending the literal
ban past the active run by a nonactive digit must **not** reuse those
rules without modification.

There is a separate well-founded certificate scheme that supports
arbitrary finite suffix duties.

## A uniform nonprogress bound

Work in a fixed finite legal continued-fraction chart with genuine
nondegenerate state hulls, compact denominator-shape ranges, a positive
lower width ratio c (after orienting the two arms), and at most two
consecutive zero-digit restriction operations. The following argument
also works with enclosing auxiliary hulls provided their own nested
cylinders satisfy these same width properties.

For any arm initially in such a state, extending by n positive digits
has relative width at most C/F_(n+1)^2, where F_n are Fibonacci numbers
and C is a finite constant independent of word and initial shape. Indeed
the reciprocal Möbius map of a digit word has derivative bounded by the
inverse square of its convergent denominator; the denominator is at
least F_(n+1). The ratio of initial normalization derivatives is uniformly
bounded on the compact shape intervals and their finite hulls, which
have a positive minimum length. Any additional terminal restriction
only shrinks the child hull. An arm making no digit progress can take
only finitely many zero restrictions, so its width remains at least
a fixed positive factor eta of its initial width; eta is the minimum
over the finite possible terminal-restriction chains and compact shape
intervals. If a chart lacks any of these properties, this uniform
bound must be re-established rather than assumed.

If a protected arm remains without positive-digit extensions while
the other arm takes n digits, the latter-to-former width ratio is at
most C/(c eta F_(n+1)^2); for sufficiently large fixed n this is below
c and contradicts the ratio constraint. Together with the bound on
consecutive empty operations, there is a finite chart-dependent B
such that at least one digit must be read on a protected arm within
B legal moves (earlier discharge of its duty is also permitted). This
argument works if both arms are protected, when positive extension
of either arm already constitutes progress.

## Finite proof obligations

Replace pure rank recursion by the lexicographic measure

    (sum of lengths of current literal residual duties, countdown),

where countdown is a nonnegative integer at most B. At any selected
move, apply the following rules to the duty list:
- A mismatching literal prefix discharges that duty; a completed
  forbidden word is rejected. If the next required digit is impossible
  in the exact new context, the duty may also be discharged.
- A matching proper prefix is removed from the corresponding duty.
  Swap arm labels exactly when the width orientation swaps.
- While any duty remains, reject moves which fire new unprotected
  flags. This retains the existing strict-donor separation.
- Any actual positive-digit progress on a duty arm reduces the total
  remaining length (or discharges it), and the countdown may reset
  to B. Without such progress, unless a duty is discharged, require
  the countdown to decrease by one. Reject a move that would underflow
  it. With empty duties the ordinary corrected strategy resumes.

If each augmented row/atom/duty/countdown obligation has an exact
cover by allowed moves to accepted successor obligations, induction
on this lexicographic measure proves finite discharge. The finite
coverage check restricts moves, so it is sufficient even without the
uniform B estimate; the estimate identifies a natural upper bound
without requiring the old rank strictly decrease through nonactive
suffixes. The usual rank restriction remains valid for the active
portions, but an entire literal suffix cannot be discarded merely
because its full length exceeds the rank. If an initial active part
alone is longer than the available active run, it may be discarded
by the existing rank lemma.

A mixed forbidden word with a sufficiently long active prefix
still crosses a cut of the old bounded moves. Its *necessary* flag
census must reflect the active part's residual length for rank purposes,
and the full literal suffix for height compatibility; an additional
nonactive suffix cannot simply be passed through the former all-active
census. Any new strategy's longer-hand terminal restrictions and
the exact chosen cut must be verified. A finite product graph can
monitor literal context even across an inactive resetting edge and
bound the new background maximum. This is a proposed broadening of
the method, not an implemented complete guarded strategy or new
interval.

## Exact-local prototype (27 December evening)

The concrete formerly troublesome donor cell 120479:31 has rank 11
and mixed duty 11312112312 on arm 1. It has ten active digits and
one nonactive final digit, so the former rule using total suffix
length would wrongly discard it by 11 >= 11. The new prototype
checks the actual initial active length instead, extends the
cache key and propagates a bounded nonprogress clock. With the
full preparatory 438,572-mark mixed candidate input, S16 / depth8 /
cutoff2 / countdown8, it **accepted the entire marked atom's local
protection** (361,353 memoized subproblems, 290,026 positive; root
not a vacuous rank drop). This is conditional on the actual
complete mixed flag census and the rest of the corrected strategy.
The prototype is not an independent full-verifier acceptance, nor
does it prove any new spectral interval. A separate exact exterior
arrival-subbox pilot at the previously failed leaf was still
running at this checkpoint.
