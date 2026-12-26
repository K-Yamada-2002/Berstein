# Independent audit of finite-rank sieve

Reviewed patched rank_gap_sieve.cpp SHA-256
dd64cd6dc075ebfa4f8f5cc0c0a465c49766f23a661d6b5aeeca8b219c4dc7b6.
This is a bounded discovery implementation of the all-path gap sieve,
not an exact unbounded semidecision algorithm.

## Rank recurrence and graph

The AC trie and failure-link construction marks each state with a
forbidden suffix (including inherited failure outputs). The transition
from any viable state either detects a completed forbidden word or
records the maximal trie suffix. For a bi-infinite path bounded past
determines the state, so any forbidden word is detected when it ends;
conversely a legal digit path produces no bad state.
Iterative elimination of zero-indegree/outdegree vertices leaves
exactly edges extendable indefinitely in both directions, including
paths between SCCs. Duplicate/overlapping bans and failure outputs
do not alter this reasoning.

For a length-i digit word, the maximizing-order key is a base-4 word
with digits 3-d in odd and d-1 in even positions.
All digits lie in {0,1,2}. Let C_i be the length-i base-4 number
whose digits are all 2. Reversing the continuation order complements
its key to C_i-key. Therefore the maximum at length i+1 is the
maximum over outgoing edges of
(3-d)*4^i + C_i - minimum_continuation_key, and the minimum uses
the maximum continuation key. The recurrence starts from empty key
zero. word() inverts exactly this coding; base 4 means no ambiguity.
Digits and encoded continuation digits are in 0..2, so C_i-key
cannot underflow. At depth <=30, all keys and intermediate scale/comp
are bounded by 4^30=2^60, so uint64 is sufficient for rank arithmetic.

Independent controls: 60 deterministic random forbidden sets,
including length-one and overlapping/redundant words, produced exactly
identical ordered graph adjacency to the standalone Python suffix/viability
implementation. All 1,896 keys across both graph directions and
depths 1..6 were independently checked against exhaustive word enumeration
instead of the rank DP and matched.

## Arithmetic

A maximal-prefix word bounds the maximal tail in the interval
obtained from [1/4,4/5]: first unequal digit gives alternating order.
Left and right extremal tails of a viable edge can be chosen
independently. Thus the maximum of upper bounds for 3-edges is
an upper bound on global height: 1/2-edges lie below 4, and
validated range 4<t<4.4 plus safe strikes guarantees a
3-edge maximum above 4. The new defensive check enforces that
invariant. Reporting gap_M requires strict peakhi<t, not approximate
float comparison; floating values are solely diagnostic.

The strike loop extends the smaller available denominator,
only accepts after its rational lower bound strictly exceeds target,
and checks each shortening again. Reversal preserves the lower bound.
Since each word occurs on a viable path, rejecting a pre-existing ban
is correct. Checkpoint resume reconstructs a strict lower bound for
each ban and recomputes Ucap; using a larger valid strike bound at
a different center remains sound. Each update certifies exclusion
only below the new Ucap.

Initial uint64 matrix arithmetic had a real overflow defect on
arbitrary checkpoint words: on 37 copies of 3, arithmetic reduced
modulo 2^64 could claim the false lower height
146871229998168434393/35051560777330806196 > 4.1, although all-3
periodic height is sqrt(13)<4.1. Patched GMP arithmetic explicitly
evaluates temporaries and works on long checkpoints.
The 3^37 control now rejects as unsafe; 2^50 131 2^50 (103 digits,
no spaces) is accepted as a valid strict strike at t=4.1. A 100-digit
all-3 tail bounds to (0.30,0.31) under GMP. Malformed targets,
out-of-range targets, and negative round caps reject. Fresh bounded
key arithmetic is unaffected by the matrix change.

## Fresh replay and independent cap verification

Recompiled patched source; generated both examples from empty
checkpoints (round cap 40, depth 30). Output was byte-identical to
the original two JSONL reports. Then ran the independent
finite-radius verifier, which imports neither search implementation
and reconstructs each strike lower bound and all viable edge upper bounds.

| Target | Bans | States | Edges | Radius | Independent cap | Minimum strike |
|---|---:|---:|---:|---:|---|---|
| 4.080492 | 61 | 204 | 453 | 11 | 1222111622/299501055 | 14849414/3639123 |
| 4.08050004 | 89 | 350 | 767 | 11 | 2932644958/718697449 | 2111450820/517449037 |

Both satisfy cap<t<minimum strike and are previously known gap regions.
Restarting from the first example's finished bans also independently
verified. No new gap or interval is asserted.

## Remaining scope

Discovery only: finite cap, equality case, no fresh words at maxdepth,
or resource cap is not evidence of nonexistence. The search can
add strikes from nonmaximizing edges at the first productive depth,
so its finite discovery behavior does not establish the unbounded
theorem's halting guarantee. Final independent replay remains
necessary irrespective of these audits. Input integer stoi allows
trailing characters; benign for the validated numerical CLI but exact
parsing would improve usability. Very long checkpoint words and graph
construction can consume memory before the postconstruction resource
check. These do not compromise the mathematical claims of the
independently replayed samples.
