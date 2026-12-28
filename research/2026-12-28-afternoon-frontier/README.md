# 28 December afternoon: exploratory frontier

**No new interval asserted by this draft.** Independently verified numerical
and theoretical results from the separate review of #152 are on main in
#153–155. This directory records experiments intended to find further
extensions, especially an independent low-background island or new closed
auxiliary chart.

## Dependency-localized auxiliary chart (R13)

Continue the chart and mask from the 27 December evening draft. A consumed
donor span is attached to the parent atom range it actually proved; surviving
atoms can retain this exact proof if every required donor span is present.
For rechecked atoms we merge the old unaffected captures and the new exact
captures, clipping and joining only their parent ranges. No recheck result
is transferred between geometries. The frozen-round argument in the
[previous cache note](../2026-12-27-evening-frontier/cache/README.md) applies;
each pass proves local queries against the prior mask, NOT closure of the
new one. A 5,000-row independent donor-only control (877,911 atoms) plus 1,000 additional
controls passed; the logs identify reuse and new-coverage failures. R6–R11
complete round summaries and checksums are included.

| round | tested rows | target atoms | removed atoms | retained |
|---|---:|---:|---:|---:|
| 6 | 302729 | 27138075 | 752351 | 469458022 |
| 7 | 279090 | 22119547 | 511420 | 468946602 |
| 8 | 243630 | 15801780 | 306374 | 468640228 |
| 9 | 212291 | 11584880 | 169686 | 468470542 |
| 10 | 200962 | 10339778 | 140628 | 468329914 |
| 11 | 187778 | 8906099 | 117146 | 468212768 |

At this stage this was not yet an invariant table or monotonic lower bound.
Correction (evening full-mask audit): the count 10 was for the selected
capture/target subset, not the full row. The actual surviving root
row 757117 still retained the complete [22,175) band and additional atoms.
The fixed selected-donor core test became
empty after 11 eliminations; a traced failure from root atom 104 identifies
a route to lost donor atoms. Deeper recovery on one frozen donor table
recovered 7 of 601 target atoms; it did not recover the critical root donor.
No reinsertion without a closed-table replay is justified.

The cache sources assume the old auxiliary chart and old exact rank inputs.
Compile in the prior cache workspace, using the same old trim flags and
geometry mask. The selector is the previous `cache-mixed-targets.cpp`.
For each new round n, execute `merge-selective-multi` on the previous mask,
this round's target list and trim rows, current capture directory, and
older merged capture directories in reverse chronological order; run
`aux/apply-trim.py`, then `cache-mixed-targets` to find precisely affected
parent atoms. Compare the recorded round JSON, target logs, and capture
manifest on replay. The large caches and masks are reproducible continuation
data, not new certificates.

## Projective transfer: 5 short bans

Three-ban base from the separately verified new strict-projective result,
with symmetric additions 1312 and 2131. Exact height guard about
4.281744192888376 (9 states). The first transferred chart gives a candidate
root 12/112, row 255, band 7..30, whose geometric span includes
[4.281744193,4.311775] **conditional on closure**. This chart was mapped
with old legal move shapes and adjacent-ratio menu. The exact residual
triage matched a 200-row control, but further passes emptied the mask.
Recentered rational chart from the actual hulls instead of inherited
hulls: 66096 -> 64098 -> 61362 -> 57597 -> 51052 -> 38227 atoms after five
completed passes. Still not closed. The adaptive menu adds all legal
word pairs up to six total digits and scores candidates heuristically;
every retained claim is checked by exact polygon clipping. Starting with
the same re-centered round 3, one adaptive pass retained 53553 rather than
51052 atoms (1944 nonempty rows; 376686 tries, 9040 split checks).
This is evidence for more flexible legal moves, not an interval; the
round took 508s and does not establish efficient convergence.

Use `BERSTEIN_PROJECTIVE_DIR` to point at the verified
`research/2026-12-28-projective` sources in main; use the prior input
conventions and run `screen.py`, `pairs.py`, `transfer.py`,
`recenter.py`, and `transfer-adaptive.py`. The saved masks plus chart
JSON are restart inputs. In particular compare p5recenter-r5 and
p5adapt-r1 only at equal chart, not as interchangeable proofs.

## Ranked prefix protection

Phase 6 for the broad 10-digit guard: 56/331 processed prefix cells
repaired, 275 remaining in that part, plus 78 suffix cells still pending.
Current total 353, including 221 with sole source state 17. No closure.
New exact height-only screens and history-family diagnostics saved
alongside phase6 results. Broader guarded paths and more local coverage
are different tasks; do not infer one from the other.
