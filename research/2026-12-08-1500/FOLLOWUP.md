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

The binary model hole contains the unrestricted periodic Lagrange and
Markov value sqrt(85481971133)/71137 = 4.10999901607940420…,
from the period 31212221232121112. The period's cyclic matrices
have trace 292373, determinant −1, and minimal lower-left entry
71137. Exact cylinder enclosures independently place all rotations
below the upper end of a rational subinterval of the hole, and
the maximizing rotation above its lower end. Thus another 3 can
fill at least a point of this restricted gap. This comparison is
not a full cover near 4.11.

The 4.33 singleton-131 depth-four atlas emptied in 13 pruning
rounds. The first full round was independently replayed using the
unchanged stock checker, over 1,337,472 rows. Both implementations
removed exactly the same 30,081 rows (whole surviving mask
SHA-256 29e876d5edd3a6ad8feb499ea96e8c6c4b3a8326f6c5fb030f2d7a96279310a2).
Only the first round was cross-checked using stock. This result
concerns the chosen depth-four atlas and covering rule only.

### Which old obstruction was an actual hole?

For the first short family above, with entry 121 / 211, the
failure at 4.1 has a structural explanation. Its central tail
sum omits an open interval containing [4.09999, 4.100001].
The adaptive outer tree found this after just 19 nodes at 4.1.
Independently, a nine-digit exhaustive check covers every allowed
extension by its full [0,1] residual cylinder, then checks all
115,600 cross-arm boxes with integer arithmetic. All boxes end
at or below 6922493/1688428 or start at or above 8157693/1989680.
Unlike a failed finite atlas, this excludes the whole open
interval from this particular entry family at every depth.
There is no contradiction with a first-pass physical entry:
that is geometric coverage by bands whose successor sets need
not all survive. The alternate 121 / 212 entry and the other
short ban set are not excluded. In particular this is not a
gap in the classical spectra, or even in the union of entries
for the first short ban set.

### Degree of the exact B19 value

The exact certificate floor g in #58 belongs to the real
biquadratic field Q(√10, √252590). The square classes are
independent because 252590 = 10 × 13 × 29 × 67, and both
coefficients in g are nonzero, so the four sign conjugates
are distinct. Every periodic Perron height is of degree at
most two: for the cyclic period matrix P, whose lower-left
entry is positive, the height is the difference of its two
fixed points, √((tr P)² − 4 det P)/P₂₁. A periodic maximum is
one such height. Thus no periodic word has maximum exactly
g, despite periodic Lagrange/Markov values tending to it
from below. This is about g, not a determination of the
component endpoint.

The same directed screen on the 23 selected entries found eight
that omit 4.1 (ranks 0, 1, 3, 4, 5, 13, 17, 21). An independently
implemented adaptive tree, using only [0,1] residual bounds,
verified all eight strict exclusions. A quick trial without
fixing either starting arm did not exclude 4.1 for any of the
23 ban sets; the whole family remains undecided. In the full
spectra the period 312122112212212 gives the exact point
√3109177604/13600 = 4.10000000263735336… inside the first
restricted hole. At the maximizing 3, the starting arms are
121/212, not 121/211; this does not assert that both full
periodic arms obey the restricted bans.

The rank-zero depth-four global optimizer did empty all
2,291,328 starting rows after thirteen rounds. The exact outer
test explains why its selected 121/211 root cannot cover 4.1
with *any* such certificate; it does not explain the fate of
all rows. An alternate 121/212 depth-four trial reached 150,000
checked cells and 249,399 unresolved reachable atoms. A finite
quadratic complement search (period ≤4, prefixes through
length 11) found no exact 4.1 pair at that alternate entry;
neither negative test rules it out.
