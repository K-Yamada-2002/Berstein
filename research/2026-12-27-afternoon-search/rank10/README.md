# Length-10 conditional guard replay

The independently generated *entire* flag set exactly matches all 416,568
non-deletion flags plus 65 explicitly checked exceptional/deletion flags.
All rank and adopted-atom premises for those initial flags were checked.
See `independent/README.md` and `independent/full-audit.json` for counts,
integer inversion and the p4 no-landing argument.

The inverse replay is a different obligation. For each range in a partial
receipt the whole flag input is loaded, but only the selected starting flags
are tested. Failed first-pass flags are retained for recursive/local repair.
`combine_partial.py` rejects gaps and overlap between receipts; it will
write a reusable first-pass binary only if the full 416,633 flags have been
checked. `resume-chunks.sh` restarts at the contiguous checked prefix.
The serial and 4-worker controls for [12345,12473) are identical.

The old chart, adopted rows and rank result inputs are the exact replay
inputs of #138. `combined-progress.json` binds their hashes and the
flag list and executable. This is only work toward a stronger rank guard;
a partial receipt is not an accepted certificate. All later inverse/local
and rank closure obligations remain necessary even after the first pass.

## One-word substitution screen

The largest individual flag contributor, state 17 / 1121311231,
was replaced in turn by each other possible length-10 active path in
the *same relaxed guard graph*, holding the other two length-10 additions
fixed. Two exact dyadic bounds on each min/max extremum are propagated
under the decreasing digit Möbius maps: the upper bound of a child maximum
gives the lower bound of the parent minimum, and conversely. The lower
bound on the edge-height maximum uses the lower maximum at both ends of
a retained digit-3 edge. The corresponding upper bound uses both upper
maxima. After 64 iterations, 106 of 106 alternatives are strictly
above the reference upper bound (the smallest separation exceeds 5.7437e-5). This is not a claim about the global
spectrum or about an optimized different family of bans, only the tested
one-for-one alternatives in the existing relaxed machine. The reference
pattern remains necessary to attain its bound in that restricted design.

## 27 December evening: complete first inverse pass

All 416,633 initial flags were checked, 408,470 accepted and 8,163
refused (to be handled by later local protection/repair). All range
receipts partition the exact full input; 4,116,744,611 incoming pairs,
3,139,237,541 boxes. The generated complete first-pass binary SHA-256
is 559944c2a53ac59c91ecc487170c140e72fe38a357e8787387c64e895738b0e8.
The first pass alone does not prove closure. The evening continuation
splits the later refused cells into disjoint complete-row subsets
while retaining the full original flag census in both runs.
[Evening continuation](../../2026-12-27-evening-frontier/README.md).
