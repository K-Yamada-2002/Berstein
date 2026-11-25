# Longer selective bans near 4.1

The original W17 language is the 17-word rule in [PR #18](https://github.com/K-Yamada-2002/Berstein/pull/18).
The verified refinement replaces two pairs (words and their reverses):

| old forbidden word | new forbidden word |
| --- | --- |
| `2212132` | `2212132122` |
| `12132123` | `212132123` |

Every replacement contains its old banned word and is strictly longer.
Thus every old legal tail remains legal. To choose the new bans, drop both
old pairs and enumerate all reversal classes of legal radius-six
3-centered windows whose rational upper bound reaches 4.0999. There
are 57 dangerous classes; each has at least one of the removed words.
The two new pairs hit all 57 classes. A greedy set-cover search gave
preference to longer words that do not discard projected 4.1 collars.
Neither the greedy score nor any projected sample is needed for safety.

## Independent replay and scope

`python3 -B longer-ban-certificate.py` reads the chosen 17-word list
`retune-2212132-12132123.json`, the original list `safe-rule-5-8.json`, and
the concrete point in `longer-ban-point.json`. It checks every candidate
radius-six window whose unrounded rational upper bound can reach 4.0999.
These windows are all illegal; for a central 1 or 2 the elementary ternary
tail bound suffices. The weaker grammar has 67 proper-prefix states and
every state can reach the all-2 loop in at most five further digits.

The two fixed outward cores A/B and A′/B′ previously tested in PR #18
are still valid at all marked heights above 4.0999: all fixed
noncentral positions have upper bound below 4.094959, verified even
with unrestricted tails in J. A radius-six window on either variable
arm meets at most the final six fixed digits, which are legal; the
terminal DFA state enforces all bans involving a variable digit.
The other noncentral windows are wholly in one arm. Hence the marked
height is maximal. For L3, repeat larger capped pieces separated by long
all-2 runs; the marks converge and other values remain bounded away
from them. Fixed exceptions wholly inside a core are not treated as
legal words in the variable language.

The point witness's bound is
`[4.100000000189510516561567,4.100000000189510516561568]`.
Its infinite tail is constant 2 after the displayed prefix, and
its variable extension has an actual `2212132` occurrence involving
variable digits. It is therefore a concrete L3 and M3 realization
unavailable as *that sequence* in W17. No assertion is made that its
value is absent from the old grammar, that an interval is obtained,
or that we have located any gap. The expanded exact q graph having
35 more live entries is not counted as a new exact witness, since
the two grammars use different suffix states.

## A value that cannot come from any exact-4.1 splice

This example also separates the new freedom from **all** exact
splices, not just from W17's accepted sequences. From the complete
centered 4.1 chart, retain the 202 accepted starting paths. Project
onto the left digit stream, treating right emissions as epsilon
edges. At length 24, the 5,571 resulting prefixes give a certified
outer union for D (left tails of all centered 4.1 witnesses). Its
intervals use the outward rational box J. The union and its
interval shift by `[0.000000000189509,0.000000000189512]` are
disjoint, with positive rational separation. The Python replay uses
two pointers; the Node replay independently reconstructs the
prefix set and uses ordered binary searches. As a negative control
the shift by zero meets the outer union.

Consequently `[4.100000000189509,4.100000000189512]` is disjoint
from `4.1+(D−D)` but contains the concrete W17-relaxed L3/M3 value
above. It is **not** a gap in either spectrum. The binary-graft
argument in [capped-fiber.md](capped-fiber.md) also gives a
full-dimensional subset of L3 ∩ M3 inside that band: keep the
displayed witness far into its all-2 tails before permitting
independent binary continuations. The resulting compact sum
remains inside the open band. Neither the pressure proof nor
this non-splice check establishes that the sum contains an interval.
