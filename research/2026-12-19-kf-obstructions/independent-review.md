# Independent review of #99

Checked the Codex head `595fed98fb7d5cf5fea64176f7aa540ca67a5bb0`
against base `ec5021cbbd0fdc652fffdc35e21f962a8f7d67ea`.
All 26 source blobs matched GitHub before adding this review.
The upstream checkout at `3d149dc34f94e67fee0bd2a9a51642a9ba8fd537`
was clean. No changes to the upstream, figure or interval ledger.

- Ran the seven local tests and the complete fixed-receipt verifier
  (36.182 s elapsed; 35.978 s user), including the 88-interval,
  56,532-point endpoint replay. Ran the 15 registry tests and figure
  consistency check.
- [Independent check](independent_audit.py), 51.275 s elapsed and
  51.146 s user: bound extrema via reverse continued fractions
  with rational endpoint tails, then check all three initial
  branch pairs and all nine forced-next cases by independent
  arithmetic. For transfer, enumerate all 23,243 legal suffix
  histories of length at most nine directly (no imported automaton).
  In both directions, all 46,486 greedy tests synchronize within
  three initial digits and enter a common periodic tail after
  the old memory is flushed. This audits the automaton transfer,
  not the template extrema calculation in the old 17-ban theorem
  independently of its own verifier.
- The old TeX and closure excerpts remain historical research
  notes; no claim is made that all old computations were recreated
  or that the finite positive controls close at infinite depth.

## Application to the two tangent charts

The thickness comparison in #99 holds after any nonsingular
Möbius map on the tail domain with denominator proportional to
`1+t x`, for `0 <= t <= 1`, not just after an ordinary digit prefix.
Indeed, precomposing with the next digit replaces t by
`1/(d+t)`, so all shapes along the longest common prefix stay
in [0,1]. Apply the same cross-ratio comparisons at the first
branch; changing monotonicity only interchanges left and right.
A nonempty Cantor subset of the image pulls back to a Cantor
subset of the original ternary language.

In particular `H` in #98 has initial t equal to the golden tail
g in (0,1); multiplying by the positive tangent ratio is affine
and does not change thickness. Each arm of either fixed chart,
**and any Cantor subset obtained by trimming or banning more
words**, still has thickness at most `(9-sqrt(21))/5 < 0.884`.
Thus no selection of two such subsets can get the usual
Newhouse thickness product above 1 in these coordinates.
This does not rule out a different split, a cover using several
donors, or exact interval inclusion. It rules out trying to
salvage that particular sufficient test merely by finding
thicker subarms in the present coordinates.

```sh
d=research/2026-12-19-kf-obstructions
python3 -B -S "$d/independent_audit.py"
python3 -B -S "$d/test_replay.py"
python3 -B -S "$d/verify.py"
python3 -B scripts/check_upstream.py
python3 -B -m unittest discover -s tests -v
python3 -B scripts/render_intervals.py --check
```
