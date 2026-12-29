# Physical height-line adaptive return and finite backtracking

29 December 2026. This is a local diagnostic, **not a new spectral interval,
gap or infinite recurrence certificate.** Both F4 donors are fixed unclosed
intermediate masks. The experiments address geometric over-refinement
and poor choice of earlier continuations instead of solely raising depth.

For fixed physical stems, the cleared homogeneous equation coefficients
(G,P,Q,-Z) are affine in height. Legal moves transport the equation by
fixed integer matrix products. The donor angle, mixed and diagonal
height-band inequalities are homogeneous linear forms, so their pullbacks
intersect the height line in a closed rational interval. Strict P,Q > 0
is tested at the retained endpoints, and therefore throughout. The old
chart also requires strict hull contact with normalized margin 1e-8.
An exact union of intervals implements height-dependent branch choice.
The compact certificates are checked independently by corner evaluation
or direct homogeneous matrix multiplication, not floating point plots.

## F4 W16 D64 formerly missed physical target

Use the same binary outward stems 122122121 / 1122212111, root row
5311 atom55, as the earlier 2026-12-29-first-physical-return package.
Solve the source atom height inequalities and inset by 1e-12.
The exact endpoints in receipts/height-domain.txt are approximately
[4.288803674073085, 4.288803729658405], width 5.55853202566e-8. The
strict original noncentral guard remains valid. At depth zero legal
terminal restrictions are allowed, not an identity transition.

| Total digit cap | Fraction covered | Components |
|---:|---:|---:|
| 0 | 0.897129419336 | 1 |
| 2 | 0.952753361991 | 1 |
| 4 | 0.996772352482 | 1 |
| 9–10 | 0.999814814313 | 2 |
| 11 | 0.999984689057 | 2 |

Four legal moves suffice to certify the depth-eleven positive union;
independent rational corner evaluation accepts them all. The residual
hole has width about 8.51e-13, down from roughly 1.03e-11 at depths
9–10. On a 10%-padded copy of this hole (not the whole parent interval),
exactly-depth-12 search finds no new return at any height, in both
implementations. A depth-13 attempt was stopped under memory pressure;
no conclusion at depth 13 is claimed.

The exact geometric incidence index accelerates enumeration. Each
legal branch has an exact rational parent chart interval given by the
image of [-1/2,1/2]. If a child is accepted it has a zero of the
equation in its square. Hence the source branch intervals must meet
the parent equation. For fixed X, the needed Y is fractional-linear in
height; its denominator stays positive by affineness and endpoint
inequalities P,Q>|G|. The derivative in X has constant sign because
the physical height line has constant nonzero determinant. The
checker verifies the linear and quadratic coefficients of the
determinant polynomial vanish. The four endpoint combinations in
height and X therefore bound all needed Y values. Sorted opposing
intervals and prefix maxima of their upper endpoints give a complete
closed overlap query, including boundary contact.

Through depth 11, brute enumeration checks 12,376,298 legal candidates;
the exact index pulls back only 869,438 (14.23x fewer). Both yield
exactly the same sorted 41,193 return spans, verified by SHA-256.
On the small residual hole at depth 12 the brute and index check
26,789,336 and 1,380,840 candidates (19.40x reduction), respectively;
both produce no spans. The indexed depth-12 run was 83s wall time
on a shared cloud computer. The full large span files can be
reconstructed by replay; sorted hashes are retained.

## Old nine-state F4 chart: adaptive finite backtracking

Use the same row429/atom56 with binary stems 12211 / 11221 from the
earlier old-chart-local-diagnostic package. The original guarded
entrance is approximately [4.291724644087233, 4.291731658576996],
width 7.014489763752849e-6. Previously one fixed length-three move
returned only width 5.153e-6, and proving a whole ambient subcell
returned by that move required depth-14 dyadic refinement along each
coordinate. Exact physical-line coverage finds one depth-two return
covering 66.41%, depth-three union 95.27%, and complete depth-four
coverage with only two selected branches (111 / 3 and 3 / 111). Full
enumeration up to depth4 evaluates 6+26+100+360 positive-digit pairs
and finds five spans. Independent direct matrix evaluation checks
strict hull contact, angle, mixed and height inequalities throughout
each selected interval. No ambient subdivision is needed.

Next iterate through actual extended stems and exact child states,
using greedy interval coverage with maximum move depth five. Each
stage consumes at least one digit. The first three stages cover the
entire interval. At stages 4 and 5 greedy choice leaves holes; after
stage 5 eight exact holes have total width 2.4237762684650483e-9.
All lie in a short range of width 7.86428758240626e-8 near the lower
endpoint. Retain covered paths and backtrack earlier branch choices
only on these holes, with the same maximum five digits. The exact
search backtracks three stages or fewer. Across 48 search nodes and
57,762 pair checks all eight holes are filled. It can pause at
50,000 checks and resume the last hole without repeating the other
seven. The initial 58 surviving path pieces plus eight new pieces
cover the entire exact original entrance through five positive-digit
returns. The independent checker uses literal legality and direct
rational homogeneous multiplication to verify every stage of all 66
pieces at both height endpoints, donor bits and strict contact margins,
and exact union equal to the whole entrance. Greedy and repaired
receipts are distinct. This is finite choice backtracking, not an
infinite closure claim.

## Obstruction to a small repeatable robust donor family

Take the four most frequent donor rows in greedy stage-five paths:
4362, 2726, 2320 and 648. For each choose an exact physical-height
midpoint inside one accepted fragment visiting that row. Check every
legal positive-digit pair through total length five for return into
the union of these four donor rows (all available bands).

| Source row | Candidate pairs | Earliest family destinations |
|---:|---:|---|
| 4362 | 1,360 | 2726 at 4 |
| 2726 | 1,647 | 2320 at 2; 648 at 3 |
| 2320 | 856 | none |
| 648 | 1,853 | none |

Direct independent matrix enumeration matches all counts and
destination sets. Thus this proposed family is not depth-five
conditionally closed if source subsets include these representatives.
This does not exclude different subsets, longer returns, other rows
or other constructions. A graph cycle at representatives is not a
cover of every point; a single fixed repeating digit cycle generates
at most one height, not an interval.

## Reproduction

From any directory run bash replay.sh /path/to/Berstein.
The quick replay uses pinned existing repo donor packages and
independently checks the positive certificates and small four-row
screen. Option --index additionally regenerates the exact indexed
depth-11 list and depth-12 residual search. Option --full additionally
performs the full brute-force comparisons and repeats the finite
backtracking discovery. The depth-12 brute phase is considerably
slower. Python standard library suffices for quick replay; the
optional large replays use C++17 and GMP. The parent packages
contain the language, geometry and noncentral-height guard checks
that must also be applied. This package pins its files via SHA256SUMS.

Actual first computation began about 12:59 UTC, Dec 29, and local
mathematical checks reached 13:13 UTC, with packaging/replay after.
The memory-heavy depth-13 run was stopped rather than risk competing
with other tasks. No paid computation or remote writes.

### Expanded obstruction: all 73 rows visited by the five-stage certificate

Enlarge the proposed family from four rows to **every** donor row visited
by the verified greedy or repaired five-stage path pieces, 73 distinct
rows. For each select a single exact midpoint-height representative of an
actual verified path segment in that row. Enumerate every positive-digit
move pair of total length at most five, testing every possible target in
the 73-row union, with no restriction to any chosen destination band.
There are 119,003 candidate pair evaluations and 89 directed
representative-to-row edges. The direct homogeneous and independent
corner methods give the same earliest return lengths and destination sets.

Peel away rows for which the designated representative has no return
to any surviving row. Exactly 31,13,10,9,5,2,1,1,1 rows are removed
in nine waves, leaving the empty set. The independent replay binds each
representative to its specific accepted five-stage path and compares
all exact move counts and destination sets before checking every wave.

Therefore no nonempty family selected from these 73 rows is closed
under the stated maximum-five-digit return rule **if for each selected
row its robust source subset includes that row's designated actual
representative**. Otherwise a first removed row in the purported closed
family would have no return within that family. This is a precise
necessary-condition obstruction to repeating the particular finite
path bank as such a robust family, not a proof that no closed table
can be constructed. New rows, source subsets excluding the designated
representative, and different move caps or geometries all remain open.
This check is now part of the quick replay; the full replay additionally
rebuilds its representative graph from scratch.

### Follow-up: 150-row bank and failure of representative cycles

The root independently expanded the 73-row bank to 150 rows using
actual first-arrival representatives. The [expanded graph
and exact replay](expanded-bank/README.md) leaves 13 rows after peeling.
However keeping the physical height and stems, rather than replacing
them with each row's representative after every move, gives exhaustive
failure of each of those 13 points before seven returns, independently
matched by direct and corner arithmetic. This rules out robust
closure of this particular enlarged bank under the same representative
and depth-five conditions; it does not rule out alternative subcells
or other constructions.
