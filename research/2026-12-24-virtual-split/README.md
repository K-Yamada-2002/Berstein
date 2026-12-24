# Proactive child-leaf refinement in a symmetric chart

24 December 2026 JST. This is a search/representation change on
the same symmetric two-triangle mesh and verified whole-language
X40 graph. **No new interval, (H), endpoint or spectral gap.**
All actual tables here remain nonclosed candidates.

Previously a child triangle touched by an image was demanded
whole, and it was split only after its own later cover failed.
Instead, for a previously unreferenced/unwanted/unproved child
triangle, inspect its four quarters during candidate capture.
If exactly one is touched, tentatively use only that child
quarter as a dependency. Do not mutate the candidate during
unsuccessful donor attempts. At a successful parent proof,
normalize the dependency set (drop descendants when the full
ancestor is requested by another piece of the same proof),
then commit just the needed new child splits. Previously
referenced cells are excluded from proactive splitting, so
retained local proof dependencies are not silently replaced.
In the exact whole-mask checker the admitted child-leaf union
is used directly; no floating virtual split heuristic enters
soundness. This is a sufficient-condition search choice, not
an elimination or universal performance claim.

## Controlled example and actual fixed checkpoint comparison

For the same synthetic affine input, root and search options,
the old symmetric closure has 20 canonical leaves, total
lattice area 10. Proactive splits give 31 leaves (14 coarse
and 17 quarters), total area 73/8, with the same root.
Both complete masks and their mirror certificates pass exact
whole-mask replay. The smaller area comes at increased row
count; this is a synthetic toy, not a spectrum.

Using the same actual X40 point-sampled candidate, root
17992705 and 98,304 pops, compare the baseline and proactive
runs. Both are floating discovery states with selected local
dependency rows, no exact whole-table certificate. Recomputing
the reachable selected-dependency graph and closed-core
pruning from the binary state (candidate_state_audit.py, no
search) gives:

| quantity | baseline | proactive |
|---|---:|---:|
| local rows in checkpoint | 96,499 | 96,901 |
| selected dependency edges | 1,623,388 | 1,338,157 |
| all reachable leaves | 459,328 | 592,233 |
| reachable unresolved leaves | 368,047 | 499,391 |
| reachable lattice area | 229,403 | 1361181/8 = 170,147.625 |
| reachable unresolved lattice area | 1470271/8 = 183,783.875 | 1150403/8 = 143,800.375 |
| extracted selected-dependency core | 0 | 0 |

The area is an exact sum of admitted triangle areas over
state pair, shape bins and sign (unit square area 1); it is
not a spectral interval length. More leaves are explored, but
with 25.8% less reachable area, 21.8% less unresolved area and
17.6% fewer recorded dependency edges. This is only a matched
floating search checkpoint comparison; there is no proof
of improved runtime, eventual closure or spectrum.
The binary state hashes are
62b09662faf5311ff61bcf1f28503e3016e0aea0a6387a6d9d297bbade548282
and 2dd310303a0750d800385db158fab0169193d431c5c3baf575026f8ad37736bd.
They can be supplied to reproduce the exact dependency census.

A deterministic sample of 12 ordinary and 12 inverse local
rows from the proactive checkpoint, plus each explicit mirror,
all passed exact shape-conditioned image and union checks.
These are isolated local rows. Their inputs and acceptance
results are recorded in virtual-local-sample.json.

## Replay

Run bash replay.sh using the sibling symmetry package
(default ../2026-12-24-arm-symmetry, or set SYM_DIR to its location).
The optional two binary checkpoints replay the exact candidate
census as well. The C++ floating source hybrid_virtual.cpp
with sym_geometry.inc and sym_invfrag.inc uses HSYM2 states
and HULL_VIRTUAL_SPLIT=1 / HULL_VIRTUAL_MAX=1. The old exact
checker is unchanged. No new proof of (H).
