# Reachable shapes and source-specific zero-digit restrictions in Y58
2026-12-25 JST, base 688bf3a709898625e204203ef38fb0f0be33118f.
Structural and exact local comparisons only. No new interval, global
gap, or closed actual table is claimed.

The earlier geometry-preserving Y58 chart kept the old broader
shape-support masks to reuse previous exploratory proof blocks. Recompute
reachable shape support using every legal K-digit path from every entire
state shape interval and all shorter actual root histories. At a terminal
point include its zero-digit restriction. The exact shape update is
r -> 1/(d+r); mark every closed grid cell meeting a path image. This
gives sufficient support for every reachable shape, including boundary
points. An independent integer-continuant enumeration checks all
images, grid alignment, shape invariants, and exact support bits:
at S16/K6 marked cells decline from 780 to 638 (of 928); at S32/K8
1008/1856, S64/K8 1668/3712. Every new fine grid cell lies within an
old supported coarse cell. This is a rooted support lemma, not
a claim of necessary reachability for each marked cell.

The old Y58 chart merges eleven zero-digit restriction states from
different ordinary sources. For example, the old partial state 44
shares the entire broad shape hull over nine different sources, even
though a zero-digit move leaves its source shape unchanged. Split all
those restriction states by source: retain each of the 47 ordinary or
bridge states, create one restriction clone per 30 incoming zero
edges, and assign the exact source state shape interval to the clone.
Every tail envelope and digit-extremal flag stays unchanged; all old
legal digit and zero edges project exactly. No old partial state is a
digit arrival or has another zero restriction. The old physical root
111111/1231 is row 93411 in the new 77-state chart. Exact graph and
shape invariance are independently verified. Rooted support K6/K8 is
regenerated and independently audited in the new graph. In particular
cloning restricts shape without changing the projected digit language.

## Fixed comparison
A frozen unclosed Y58 candidate was the previously archived broad
row mask minus its 890,722 inherited heuristic deletions. Choose the
1,952 atoms removed by a matched 4,096-pop baseline repair attempt
(root 77489 atoms 87–90). These include some atoms that pass against
the initial frozen mask: later deletion may have removed their donors.
No assertion that an atom is globally impossible follows from this
experimental selection. Original frozen candidate SHA256
c9aaeaf675e034d5af3c6fbbeb50aadb28d38b507895efd48773b261f0a379ec.
The same candidate is used for all comparisons; in the clone case copy
every old row to every corresponding clone pair. A separate stream
audit checks every pair block, not just sampled rows.

| local checker | accepted |
|---|---:|
| old S16 support | 523/1952 |
| freshly rooted S16/K6 | 524/1952 |
| S32/K8 | 531/1952 |
| S64/K8 | 531/1952 |

All pass sets are nested. Refined shapes give only a small improvement
to these fixed sufficient local tests despite the marked-cell reduction.

The 77-state chart expands these same 1,952 rows/atoms to 7,879
clone comparisons. S16 all-clone acceptance 530, any-clone 696,
3,986 individual. S32 all-clone 531, any-clone 700, 3,992 individual.
Compared with the uncloned S32 chart, all old successes survive in
every clone at S32, with no additional all-clone success, but 169
previously failing atoms now pass in at least one clone. A future
closed table may retain only such successful clone states as distinct
donors, subject to actual transitions and complete closure. This is
the gain from remembering which state the restriction comes from,
not a new spectral conclusion.

The full-mask local verification was traced on all six comparisons.
Union of consulted old donor rows: 13,906 nonempty rows with 2,474,003
atoms. The supplied compact projection is the frozen data on exactly
those rows (others empty). Full and projected arrays matched in all
six runs with the original uninstrumented verifier. The projection
need not preserve other queries. All arrays, shape and graph checks,
and full remapping receipt are independently replayable.

    bash replay.sh /path/to/Berstein /fresh/work-directory

Requires Python 3, C++17, xz. The original static chart is the public
D3328 Y58 chart with D returned to the original 208 (all other bytes
as prior D208), and original verifier source remains unchanged.
