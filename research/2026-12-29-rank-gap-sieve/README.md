# All-path gap sieve with exact alternating-prefix ranks

This is a faster finite search implementation of the
[all-path gap sieve](../../theory/verified/2026-12-26-all-path-gap-sieve/README.md).
It builds the ordinary suffix automaton using a trie and failure links,
then removes vertices with no infinite past or future. It retains
all viable paths, including transitions between SCCs.

**No new gap or included interval has been found in these runs.**
The algorithm is a bounded, fixed-precision experiment, not a decision
procedure at every input. A returned "unknown" has no spectral
interpretation. For a positive "gap_M" result the independently
checked exact graph/cap/strikes are required.

## Exact finite maximum envelopes

On [1/4,4/5] the ternary individual digit images are pairwise
separated, so continued-fraction order for distinct length-k prefixes
is alternating lexicographic order. At k=0 all prefixes are empty
and have rank zero. Given the common ordered dictionary of all
extremal prefixes at length k-1, with K ranks sorted by increasing
fraction, a candidate prefix d followed by previous rank r has key

    (3-d)*K + K-1-r.

The sign reversal is the monotonicity of x↦1/(d+x). For each
vertex its minimal key uses the largest-rank tail at the terminal
vertex of each outgoing edge; its maximal key uses the smallest-rank
tail. Compare these keys over all next edges, including nondeterministic
backward edges. The global order is the increasing order of these keys.
Compress the keys that actually occur as extrema over all vertices
to consecutive ranks. Thus induction gives exactly the same
chosen prefix words as the slower explicit-string algorithm.
Reconstruction follows a recorded compressed key and previous rank
at each depth. Equal keys mean equal digit words; there is no hash
comparison or probabilistic deduplication.

At each length compute exact outward rational envelopes for the new
dictionary entries by one reciprocal update of the old enclosure.
For a scaled tail interval [l,h]/Q where Q=10^18, use

    [floor(Q²/(dQ+h)),ceil(Q²/(dQ+l))]/Q.

For every possible true infinite tail, at length N its prefix is
between the two chosen extremes; the maximal prefix hull's upper
endpoint is therefore an upper bound for the true maximum, and its
lower endpoint bounds from below some realizable infinite tail
because every retained vertex has a continuation. Left and right
arms can be independently concatenated at a graph edge. All bounds
are outward. Integer products are below 2^127, and unsigned scaled
heights below 2^64. The only possible large indices are bounded
by the explicit K check and allocated graph sizes. This implements
finite-prefix bounds; it does not require computing the eventual
period of a greedy tail.

Whenever a central lower bound exceeds t, shorten the exact finite
prefix pair while keeping a strict lower bound. Its centered word
(and its reverse, which has the same lower bound) is a valid
necessary strike: every bilateral word containing it has maximum
above that lower bound. Retain the minimum certified strike lower
bound across iterations. If the final all-path upper cap is strictly
below t and the minimum strike lower bound strictly above t, one has
a true gap. If the precision or finite horizon is insufficient,
or the round limit is reached, report "unknown". This is a
conservative bounded implementation, not an alteration of the
underlying semidecision theorem.

## Matched measurements

The slower reference fast_sieve.cpp uses explicit alternating
extremal strings. rank_sieve.cpp compresses them into ranks, and
rank_dp_sieve.cpp also carries the outward envelopes through the
rank dictionary, avoiding re-evaluation of long digit strings.
The following matches use horizon 52 and maximum 25 iterations.
All output words, peak bounds, statuses and iteration counters
are byte-identical between the explicit-string and final-rank versions.

| t | final states | status | string wall time | rank+DP wall time |
|---:|---:|---|---:|---:|
|4.308910302014802|188,340|unknown|67.745 s|3.987 s|
|4.2870786870|199,086|unknown|71.925 s|6.101 s|
|4.1337|117,334|unknown|38.540 s|3.112 s|

These are matched finite computations (roughly 12–17× on this
machine), not a general complexity bound. The entire selected
ban list at each candidate was also verified by a separate
2^64-integer outward reciprocal implementation, checking literal
occurrences independently of the rank algorithm: 13,027, 14,331,
and 8,911 necessary words, respectively. The two positive
controls at t=4.080492 and 4.08050004 reproduce the previously
known gaps, with valid but not identical forbidden lists to
the earlier exact-arithmetic Python search. Each final graph and
every strike in both control outputs passed the published
independent Fraction cap verifier.

## Reproduce

From this directory, create a disposable build directory, compile
each C++ implementation with -O3 -std=c++17 and run

    ./rank_dp_sieve 4.080492 52 25
    ./rank_dp_sieve 4.08050004 52 25
    ./rank_dp_sieve 4.308910302014802 52 25
    ./rank_dp_sieve 4.2870786870 52 25
    ./rank_dp_sieve 4.1337 52 25

Compare output to the matching compressed JSON in receipts (gzip
for storage only). The control receipts are plain JSON; use the
existing check_all_paths.py in the all-path-gap-sieve package on
them. The distinct validate_strikes.py takes decompressed JSON
files and reproduces rank-dp-strikes.jsonl. Re-running the explicit
string version is optional; it matches every output exactly.
The matched logs and durations are retained.

This improvement addresses the computational cost of each all-path
iteration. It does not remove the exponential growth of the
necessary-language graph at unresolved thresholds.

The final implementation was also recompiled with undefined-behavior
sanitization enabled and exactly reproduced the 25-round first
hard-candidate output. Deeper runs (60-digit horizon, 30 rounds)
reached the following frozen candidate sizes:

| t | bans | viable states | upper peak minus t (approx.) |
|---:|---:|---:|---:|
|4.308910302014802|59,359|1,036,466|6.41e-8|
|4.2870786870|64,829|1,093,802|1.29e-7|
|4.1337|33,109|537,452|1.20e-8|

All three remained unknown. These differences are upper bounds
relative to the current finite necessary-language graph, not actual
gap widths or distances to M. Thus even with exact rank compression
the graph grows rapidly before it resolves candidate scales. The
compressed deeper receipts can be regenerated by changing the
last two arguments to 60 30.

The independent dyadic literal-word auditor also verified every one
of the 157,297 strikes in the three deeper outputs (59,359 + 64,829
+ 33,109) in a separate 33.209-second run. This confirms that all
recorded restrictions are necessary; it does not turn a remaining
upper peak into an attained global gap. See deep-strikes.jsonl.

## Exact warm restart across nearby thresholds

seed_sieve.cpp accepts a fourth argument: a text file with one
previously generated banned word per line. It does **not** assume
the old strikes are valid at the new parameter. Every word is
retested directly at every digit 3 with outward arithmetic, and
kept only if it gives a strict necessary exclusion at the new
threshold. Its reverse has the same certified bound. The minimum
over the actual rechecked strike bounds is used in the new gap
test. This enables two modes: resume at the same threshold,
or transfer only safe bans to a new threshold.

Example: write the "banned_words" array from any JSON output as
one word per line. Starting the second control from the first
control's list retains 63 of 69 words; in six further rounds it
produces the identical 95-ban, 361-state gap graph, with full
independent exact cap verification. Starting from the 59,359
deeper candidate words at the same threshold and running zero
further rounds reconstructs the entire previous million-state
result byte-for-byte in 20.228 seconds; this is a useful
checkpoint validation, not a newly verified gap.

An additional exact binary-search shortening trial (binary_sieve.cpp)
uses nested-prefix monotonicity to find the first successful
balanced prefix length and shrink each arm by binary search,
instead of testing lengths one by one. The outputs matched all
five previous controls and candidates byte-for-byte. It was slower
in the three hard matched workloads (7.817, 7.073, 4.481 seconds
versus 3.987, 6.101, 3.112), so this variant is archived as a
negative performance test and is not the default.
