# Follow-up: exact guards, and several still-open searches

[PR #58](https://github.com/K-Yamada-2002/Berstein/pull/58)
subsequently proved the exact B19 guard and interval on the unchanged
table, and strict periodic accumulation from below. The data in this
draft about larger candidate intervals do **not** accompany that PR.

## Exact analytic guard for the pending candidates

Run `python3 marked-exact-envelope.py BANS LEFT/RIGHT 120 > trial.json`,
with the actual comma-separated outward forbidden words, then
`node audit-marked-general.mjs trial.json`. The second program
independently rebuilds the graph, obtains directed integer bounds,
and derives the two quadratic tails of each potentially maximizing
edge from its periodic matrix. Exact ties are tested by rational
coefficients grouped by radical square class; no integer factorization
or floating tolerance is needed. If potentially maximal edges are
not proved tied at the chosen precision, this version rejects rather
than quietly choosing one. The general method was compared with the
dedicated B19 audit at all 66 reported decimal places.

| Added word to B20 | Noncentral guard (decimal prefix) | Atlas status |
| --- | --- | --- |
| `1213111312` | 4.3733283902576073588115… | open |
| `1311131212` | 4.3734383439442902789120… | open |
| `3121212131` | 4.3734589681617175850060… | open |

The guard already accounts for all center offsets, including words
crossing the marked 3. It is not a range certificate. The first two
pure arm graphs also pass the mismatched-period and strong-connectivity
test used for B19: these analytic values themselves admit periodic
approach from below, even though an interval extending from them is
not yet established. For the third, that particular sufficient
criterion fails because the minimal periods are both 14.

A local screen of truncations and one-digit variants of the entry
arms found no shorter pair with both coarse central hull spanning the
target window and the same uniform guard. It did find a few longer
variants. This does not rule out other roots, an improved lower floor
with nonuniform guards, or another proof. See `screen-marked-entries.py`.

## Paired numerical controls

- Broad reciprocal/eager and medium projected runs still had 28,187
  and 60,924 reachable atoms without a completed witness at their
  recorded checkpoints. At both checkpoints, pruning only the chosen
  witness dependencies found no self-contained subsystem. This does
  not test alternate witnesses.
- Fresh reanchoring on the broad cut: 55,000 checked cells, 39,225
  queued. The B19 positive control with the same reanchoring also
  remains open (35,000 checked cells, 27,437 queued), even though its
  original atlas gives a proved interval. An unfinished reanchored
  search is therefore specifically not evidence for a gap.
- Singleton 131 at 4.33: exact entry and guard are easy, but the
  depth-four candidate lost all four tested approaches by its eighth
  pruning round. Deeper bounded menu trial, restricted to 88,394
  verified licensed labels or generalized shallow labels, stopped
  with 174,373 unresolved reachable atoms after 42,000 cells. Neither
  the shallow nor the deeper screen is a spectral exclusion.
- Four directed classical Markov searches around the old left
  frontier and 4.32999 capped their outer trees. No global gap verified.

For a future Lean port, the new guard naturally separates graph-language
semantics, a finite tail-enclosure induction, and a pair of quadratic
identification checks. It need not start by formalizing a million
new successor rows; the adopted table is unchanged on #58.

## Short-word controls around 4.1 and the B19 floor

In a finite census of 221 reversal-symmetric reduced ban sets with at
most four words of lengths two and three (at most three reversal
orbits), 23 passed the bulk-bound and depth-three entry-hull screen
at 4.1. All 23 passed an independently rebuilt exact one-mark guard
for one of the screened entries. In particular:

| Outward bans | Entry | Noncentral cap, approximately | Rows on first pass (before → after) |
| --- | --- | --- | --- |
| 131, 132, 231 | 121 / 211 | 4.074019285 | 1569 → 1481 |
| 131, 213, 312, 313 | 121 / 211 | 4.07921561 | 7014 → 6691 |

For each row set in this table, the physical entry still covers
[4.099995, 4.100005] after the stock one-step checks. The checks took
the full atlas as child inventory, so this does not give a closed
family. At 4.101 the corresponding counts were 5161 → 4666 and
7072 → 6584, also with entry surviving one pass. Iterating the
depth-four rule instead of just checking the entry is the harder
step. Root-directed depth-four trials lost their selected demanded
rows in both cases, and the depth-five test of the second also lost
its chosen entry. These are diagnostics of a sufficient cover rule,
not exclusions in the spectrum or in either proposed tail set.

As an exact alphabet control, the isolated center-3 family with
both outward tails over {1,2} has a gap around 4.11, with endpoints
(772644849 − 9247√3)/187987602 and
(2316807437 + 51337√3)/563721622. The JavaScript audit checks all
131,328 unordered pairs of nine-digit binary cylinders with exact
quadratic arithmetic and verifies attainment of both endpoints.
This gap is for 3 + C({1,2}) + C({1,2}) only. Separately, near 4.101
the selected depth-four binary atlas, starting from all 452,608
rows, reached the empty mask after ten pruning rounds; that does
not prove a gap at 4.101.

Independently checking every marked noncentral edge also shows an
exact plateau of the B19 guard across B10 through B19, not merely
equality of the unmarked bulk maxima. B10 uses the additional word
1312121213. For the existing window, the B10 projection shrinks the
cover atlas from 130 to 94 states per side; on its initial projection,
4,030,246 rows have exactly unchanged local child inventories and
2,467,350 do not. Initial physical entry and exact guard verified;
these counts do not by themselves show that a B10 mask is closed.
