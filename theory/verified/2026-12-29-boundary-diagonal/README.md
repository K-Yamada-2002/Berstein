# Independent review of boundary fibers and the near-diagonal law

Scope: owner research branch PR #152, boundary-fibers at
49f613632e683515bd2482cfe814959d6668513c, diagonal at
0b625fc60ad8a61f70b95212ee6b1506af59470f.
The projective/boundary directories are byte-identical between these
two commits. This package is local only; it does not update any
interval endpoint, table registry, or remote branch.

## Analytical results

- [Criterion](criterion-independent.md): independent proof of equivalence
  of transfer hypothesis H, a projectively stable identity neighborhood,
  and a uniform exponent drop for all unstable-map contact tubes.
  The assumptions are a strongly connected finite deterministic digit
  graph with 1 and 2 self loops. No finite recurrence or primitivity is
  required. The actual H for the nine-ban background remains unresolved.
- [Boundary fibers](boundary-independent.md): the exact finite
  simultaneous cut at exponent .22 yields a uniform local alternative
  at exponent .2199999, including arbitrary small Lipschitz perturbations
  and small C^{1+gamma} changes in the maps. Thus the Assouad dimension
  of any removable level fiber in the three-ban product is at most
  .2199999; the union over removable levels has dimension at most
  1.2199999. The proof includes the treatment of exact seams and
  lower-dimensional cases, the iteration of enlarged successful cells,
  and error margin for the exponent.
- [Marked arms and sharp mobility](marked-independent.md): analytic extraction of exact marked arms from checked graph, including the strict competitor margin via root-avoidance and the Q_N^-4 radius. The finite input is independently rechecked by independent_marked.py.
- [Near-diagonal law](diagonal-independent.md): independent two-variable
  reduction to the one-variable Naud high frequency estimate. Under
  primitive prefix-free CF graph assumptions, conformal product measure
  has the announced near-diagonal density with power error; the
  shrinking tube law, necessary gap-cost of any displacing projectivity,
  and difference-set Assouad spectrum=1 near theta=1 follow. The
  stronger lower spectrum exponent and ordinary dimension equality
  use Moreira's smooth image theorem; verified the nonessential affinity
  hypothesis directly using unequal reverse-periodic CF shapes.
  These external theorems are identified in the document; their proofs
  are not reproduced. No (H) conclusion.
- [Independent graph checker](independent_graph.py): three-ban and
  nine-ban graphs strongly connected, respectively 10 vertices
  /26 edges and 20/46, with 1 and 2 loops. Independent exact rational
  greedy check proves global three-ban ceiling 6sqrt(1495)/53, not
  just a floating-point estimate.
- [Independent marked checker](independent_marked.py): rechecks necessary
  words, suffix automata, exact rectangle intersections and all
  transitions of the marked state graphs, reconstructs their entrances,
  exceptional noncentral maxima and root-avoidance, and rebuilds the
  deterministic projected core using Hopcroft refinement. Shares only
  the pinned candidate state enumeration and exact critical period
  words, while validating all admissibility/schedule and transition
  completeness independently.

The three-ban boundary theorem concerns the entire product, rather
than the more restrictive nine-ban set. Its mobility consequence
allows the central height to change in a band around each marked
4.1 or 4.3 word while preserving any finite prefix and strict local
competitor margins. It only provides the remote ceiling 6sqrt(1495)/53,
which is above those heights. **This is not an interior-point result
for the ordinary spectra.**

If using the near-diagonal estimates on the marked arm projections,
independent mixed heights near the mark have measure zero and
ordinary dimension 2*delta<1, yet their quasi-Assouad dimension and
terminal part of the Assouad spectrum are 1. This cleanly separates
arbitrarily fine power-scale density from actual interval containment
in a restricted mixed family. Any gaps of such a family need not be
gaps of all L or M.

## Further independent quadratic contact estimate

[Near-identity approximate returns](near-contact.md): independent scalar renewal proof with exact rational contact identity, tested on 2,184 cases. Uniform power-law approximate intersections; the projective return radius grows, which is why this is not exact stable intersection.

## Exact replay

The directory pinned/ is a git archive of the relevant source
subdirectories at 0b625fc6 and includes their imported files and
input receipts. The script replay.sh runs only standard-library
Python 3 (assertions enabled, no third-party install). It regenerates
the owner exact cut and both clipping passes, the marked-arm and
pressure checks, then both independent checks. One process at a
time; the two large clipping passes take several minutes. Check
SHA256SUMS before running to ensure frozen inputs.

## Completed receipts

Python 3.12.16, assertions enabled, sequential execution.
The boundary replay log records all five checks. Both exact
clipping implementations agree:
366,347 cases, 41,506 terminal cuts, maximum 53 expansions,
12 live nodes, upper cost 0.999990903961. All four projective
negative controls were rejected. The independently implemented
greedy geometry check verifies all ten charts and 30 rounded
cost factors. The three-ban global maximum is exactly
6sqrt(1495)/53 (period matrices checked separately).
Here the boundary suite took 17m47.757s wall, 15m58.207s user
CPU, slower than the original machine; no shortened time limit
was imposed.

The diagonal source replay regenerated its three JSON receipts
byte-identically and passed its explicit matrix-return check.
Its elapsed time was 19.905s (19.354s user CPU).
The exact 2/3 pressure signs for the one-ban, five-ban, and
nine-ban languages are reproduced. Although the polynomial
residual is tested on [.2,.8], iteration should be done on the
invariant subinterval [.25,.8] contained therein.
The independent exact three-digit binary minimum derivative
sum at exponent 1/2 is 557994487/549078816 > 1, proving
that the nine-ban background dimension is >1/2 since all its
bans contain digit 3 and the graph is strongly connected.
Together with the tested upper sign this gives 1/2<d<2/3.

The separate marked verifier passed in 29.711s (29.481s user CPU).
It independently rechecked the full raw transitions, complete
entrances and sharp competitor estimates, including absence of
the common root throughout all exceptional greedy inward streams.
It reproduced these counts:

| q | Raw vertices / edges | Entrances kept / rejected | Visible 3s / exceptional | Subsets / minimized | Primitive core vertices / edges | Transient digits | Binary exit vertices |
|---|---:|---:|---:|---:|---:|---:|---:|
| 4.1 | 1210 / 1392 | 202 / 4 | 823 / 4 | 919 / 145 | 144 / 199 | 1 | 387 |
| 4.3 | 5162 / 6494 | 38 / 14 | 1739 / 4 | 2426 / 436 | 434 / 675 | 2 | 1459 |

Four direct rational polynomial residual tests on the independently
reconstructed cores give .24 < delta(4.1) < .25 and
.31 < delta(4.3) < .32. These broad brackets are sufficient for
all sharp local mobility and measure-zero/Assouad conclusions in
this audit. The previously published much narrower pressure
brackets are not recomputed here; no exact digit matching between
earlier and current pressure automata is needed for these conclusions.
The first attempt of the independent marked checker referenced a
locally held bounds variable as a Chart object attribute; corrected
to compare against the actual returned value. That failed setup
attempt is retained separately and is not used as evidence.

The analytical results are proved as mathematical consequences of
these finite receipts and stated primary-source theorems. They are
not numerical measurements of the asymptotic exponents. No claim
of a solved H, new spectral interval, or full spectrum gap is made.

The archived pinned source is stored as pinned.tar.gz to keep the
public proof directory compact. Unpack it into a disposable copy of
this directory, verify the original pinned-source-SHA256SUMS (which
includes the original README, retained as pinned-source-README.md),
then run replay.sh. The original independent audit is retained
verbatim except for the appended link and archive instructions.
For the original manifest, temporarily copy pinned-source-README.md
over README.md in the disposable replay copy. Alternatively verify
the extracted paths beginning with ./pinned/ against that manifest.
