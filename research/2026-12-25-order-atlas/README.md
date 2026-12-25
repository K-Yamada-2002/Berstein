# Local donor-order comparison using an audited rooted shape atlas

2026-12-25 JST; main pin `688bf3a709898625e204203ef38fb0f0be33118f`,
upstream untouched. **Search-method improvement only. No complete closed
CF table, new interval, or spectral gap is claimed here.**

The candidate is the higher-cap nine-ban B language of the accompanying
6-local classification. It has 30 chart states including the two partial
menus, W=160 width-ratio bins, D=256 normalized height atoms, 64 elementary
ratio slots, memory=1 and log width span 1.9. Physical root 1132/12111,
row13071 atom124, has exact guaranteed band
[4.2882899982990924947591492021281,4.2883046133071247298145387438844].
The fixed guard threshold is 4.2881. **The root band would only be
contained in the spectrum if a complete recursive cover were closed.**

## Change

Reuse the independently verified nonuniform dyadic past-shape atlas from
the preceding `2026-12-24-atlas-diagnosis` package, but integrate it in the
run-compressed reverse-dependency discovery engine. The atlas contains
1414 cells, 623 supported and 791 excluded. A separate exact audit
regenerates every legal K=7 past path, all short actual root histories
and terminal zero-digit menus (38471 paths,1930 early paths,74680 final
menu images). Any actual physical shape reached from this root belongs
to the supported union. Thus the conditional shape checker has exactly
the already proved rooted premise, not an assertion for arbitrary
past-shape parameters. Variable per-state dyadic knots replace only
the uniform coordinate samples and bisection ranges.

For greedy local covering, a valid exact proof can use very different
sets of donor atoms depending on traversal order. Compare four orders:
0 unchanged; 1 reverse digit/axis/menu order; 2 menus before ordinary
donation; 3 descendants first. They visit only the same legal moves.
The exact inequalities, reachable ratio restrictions, interval
subtraction, and capture-narrowing calculations are unchanged. In the
actual updated discovery solver, after an exact success with enough
unproved donor volume, repeat order 1 (optionally 2) and retain the
lexicographically smallest exact successful capture by unproved volume,
undemanded volume, total volume and run count. A failed alternate leaves
the prior successful proof untouched. There is no acceptance based on
score. Order 3 was deliberately excluded from this production policy:
it produced much larger donor volume on the control.

## Exact matched local experiment

The fixed source is the full 40-sweep **floating candidate** mask, SHA
in `source-sample-sha256.txt`; this is *not* a proven closed mask.
Test 128 deterministic atoms: the physical root atom first, then
indices at k/127 across nonempty rows for k=0..126, choosing the center of
the longest retained run (tie favor lower starting index). All four
orders accept each tested local atom in the same fixed input under the
same exact atlas. Comparing baseline vs least total donor volume of the
four:

| comparison | result |
|---|---:|
| baseline accepted | 128/128 |
| at least one order accepted | 128/128 |
| strict donor-volume reductions | 51/128 |
| sum of per-target distinct captured atoms | 832 → 615 (−26.1%) |
| physical root captured atoms | 12 → 6 |

Order0,1,2,3 total captures were 832,687,768,15918; minima selected
77,43,3,5 respectively (ties favor lower order). The comparison concerns
local, already successful proofs, not a universal improvement or
runtime result. The search solver's dynamic score prioritizes
unproved/undemanded donor counts instead of total width alone.

The local experiment's inputs use only 1975 distinct donor row queries;
the exact sparse projection stores all these source rows, every
queried row nonempty. The projection replay refuses unrecorded queries
and requires every recorded query to occur. The original full-mask
projection was checked byte-identically against the independently
replayed local receipt. The compact projection alone proves the fixed
projected local result; the full candidate is not required and is not
claimed rigorously generated. Both baseline/chosen donor sets are
verified to be canonical subsets of their source rows.

Most importantly, every selected dependency mask is replayed **separately**
using the already audited arbitrary-knot adaptation of the original
integer fixed verifier, with all rows blank except the dependencies of
that specific target. All 256 baseline/chosen projected local checks
pass, independently of the discovery traversal and its conditioned
ratio extension. This certifies the reduced local dependency volumes
and no more. An actual closed mask would still need full closure, root,
guards, padding and infinite continuation checks.

Replay:

    bash replay.sh /path/to/Berstein /fresh/work-directory

The main-pinned source patches are narrow (generate source from
`2026-12-24-run-mask/source` and original `verify.cpp`). The local
probe's projected donor-query logger is separate from the solver.
The replay independently regenerates chart, root binding, geometry and
atlas, compiles both versions, checks exact query projection, receipts,
all 256 per-target independent local proofs and final summary. The
nonuniform checkpoint magic deliberately differs from uniform HGZ1;
do not reuse checkpoints with different atlases.

The replay also independently reruns the Python Fraction and Node.js
directed-height guards at radius24 for the literal B root and checks
all 529 padding-prefix pairs. The guard validates noncentral positions
only, not the recursive cover.
