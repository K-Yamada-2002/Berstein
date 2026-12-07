# Short-word controls around 4.2 (not a verified interval)

One Markov and Lagrange construction uses two outward words, 131 and
313, and fixes the initial two digits of each arm to be 11. The
old all-position guard argument is easy here and independently
passes on [4.19999,4.20001]; there is a physical entry on the
permissive candidate mask. This is not enough to close the rows.

Compare otherwise identical 18-state atlases (memory 2, 32 elementary
bands, ratio cut pitch 51/50 and bin indices -64 through 64, extreme-tail
spine depth 10, extra balanced moves with denominator ratio ≤3/2)
at ordinary move depths 4 and 5. Depth 5 expands the menu from
11,327 to 71,386 pairs. It requires widening the search helper's packed
index from 16 to 32 bits; the independent stock verifier is unchanged.
The deeper menu barely changes what survives the early pruning:
after 8 rounds, 658,331 survivors versus 642,571. The required
entry is lost in round 11 in both tests, with 2,285 rows remaining
at depth 5 and 1,851 at depth 4. Exact searches in each frozen
mask via initial pairs using 11 or 12 on each arm and up to seven
further digits per arm find no physical chain covering 4.2.
This diagnoses the tested atlases and masks, not the true sum
of the two Cantor sets.

There are concrete reasons not to infer a dimension obstruction.
Look at the words of length 8 that can be read from the empty proper
suffix of `{131,313}` and end again at that suffix. They are 1,611
genuinely independent return blocks; any concatenation is legal. On
the full ternary tail range [1/4,4/5], the minimum derivative for a
block with continuants (c,d) is (5/(4c+5d))². Directed integer power
comparisons give a sum of these minima to the power 579/1024 of at
least 1008494358541 / 10^12, strictly above one. The return-branch
IFS has disjoint cylinder ranges and bounded distortion. Thus its
Hausdorff dimension exceeds 579/1024. Each 11-rooted tail contains
a Möbius image of this set (prepend 1122 to reset the suffix).
This does not give an interval sum. The separate quadratic census
also finds 173 exact representations of 4.2 among tested prefixes
and periods; they are points, not an interval.

Run the dimension/census calculations independently with
`python3 src/dimension-loop.py` and
`python3 src/rational-centers.py 4.2 131,313 --depth 8 --period 7`.
The exact physical entry and guard receipts are available in
`results/`. The working data are part of a scoped negative
experiment only and do not change the theorem registry.
