# A third outward restriction for the R7 construction

This certificate proves inclusion of [43734765611/10000000000, 4.37347684] in both
ternary spectra. Its exact decimal left bound is 4.3734765611.
The overlap with #53 extends the verified connected interval
containing 4.52 by about 5.6255e−8. It does not identify the component
endpoint.

## What changes relative to #53

Keep the same paired outward roots `11133/12132`, transition labels,
shape and ratio atlas, and 32 elementary bands. Add the outward word
`13121212131113121212121` on each separate arm. The directional
suffix graph has 140 one-sided states; this refinement removes 714
transitions on 10 sides. More suffix states need not mean a broader
restriction, and arithmetic row counts across these graphs are not
directly comparable.

Projection of the #53 bitmap was an initial condition for search,
not a proof. The frozen table contains 12,251,402 selected rows.
The fixed table passes the independent stock checker across all 19,600 geometries, with zero failures. See `verification.json`. The physical entry was checked separately.
The marked height is realized using the same successor and
interval-nesting argument as the previous R7 certificates.

At the published rational lower bound, two independent radius-24
calculations bound every noncentral position, with no bulk exception
to resolve separately. Their terminal boxes use unrestricted ternary
continuations outside the observed positions. The one-sided Lagrange
witness uses the same outward zones and a separator of length at least
71, with the 68 endpoint contexts replayed independently. Increasing
the copied centered ranges and separators ensures limit windows
either retain a marked placement or stay wholly in a directional zone.
No condition is imposed across a mark except the explicitly checked
near positions. This is a computer-assisted certificate, not a Lean
theorem.

## Reproduction

Run `bash research/2026-12-06-r7-third-outward/verify.sh` from a pinned
complete checkout. The fixed graph and mask are identified by
`input-sha256.txt`. `--local-only` replays the graph, physical entry,
guards and seams, without the independent complete successor-table
replay. Set `AUDIT_JOBS` conservatively on a machine with limited RAM.
