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
