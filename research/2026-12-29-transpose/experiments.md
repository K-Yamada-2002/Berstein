# Checks for the square denominators

29 December 2026 UTC. Base `18eacac0b67d3785ffd3e0e5b19ef014801aa3f6`.
Unchanged submodule `3d149dc34f94e67fee0bd2a9a51642a9ba8fd537`.
All jobs were local and single process. CPU times are approximate
seconds. The direct verification uses the earlier [paired
entries](../2026-12-29-tangencies/README.md), [slope checker](../2026-12-28-steep/check.py)
and [polynomial inequalities](../2026-12-28-rational-variation/polynomial.py).

## Replay

Run from the repository root with assertions and standard Python 3.12.

```sh
set -e
d=research/2026-12-29-transpose
mkdir -p work/transpose
(ulimit -t 20; python3 -BS "$d/marks.py" > work/transpose/replay.json)
cmp work/transpose/replay.json "$d/verification.json"
(ulimit -t 20; PYTHONHASHSEED=782 python3 -BS "$d/marks.py" > work/transpose/hash.json)
cmp work/transpose/hash.json "$d/verification.json"
```

Completed with equal output in 5.85 and 5.98 seconds. SHA-256
`dae7b7aa3df5d6b9538c6f740f036768be426d114eaf5a9858d3972fb2fb678a`.
The [checker](marks.py) establishes finite inputs. The argument
about infinite codes, coverage of short time windows and
multiplicities is in the linked proofs.

## Development record

All scratch commands used `python3 -BS` with scripts in
`work/transpose` or equivalent short standard-input checks.
The limits after slashes are CPU limits. All completed except
where noted. The scratch results are for reproducibility of
choices, with no completeness claim for the search.

* Two inspections of the [nine-word graph](../2026-12-29-diagonal/threshold.py)
  used pads of 0 through 8 twos and the binary words `1112`
  and `2111`, also `12,21,1122,2211,1121,1211,1221,112112`
  followed by two twos. Both transpose words return to the
  all-2 state after the two twos. About .04/5 each.
* `pick.py 5` rebuilt the lower paired graph at $31/7$,
  computed its single live component and first paths, and
  tried ternary joins in increasing length, up to 5 or both
  signs found. Look for positive semidefinite rank-one
  symmetric part and admissibility across the middle.
  Stopped at length 2. The length-one hit at 201 works on
  its own with both parities. About .11/6. A directed parity
  check gave all 2,386 combinations of state and parity and
  the odd paired return `121212331,321212113`. Replayed the
  $0.510$ bound with history threshold 12, .14/5.
* At the determinant-100 state tried the two orientations
  of the matrix and exits of length through 8 on digits
  `123`, stopping after a length with over four hits. The
  second pass restricted to binary words of lengths 5, 7,
  9 on the displayed orientation. About .03/4 and .03/5.
  Used the first of the two binary hits of length 5. The
  shorter `132` would require other height checks.
* `seam.py` and `seam8.py` tried both entry orientations
  and separator digits 1 to 3 with 5 or 8 visible sites on
  either side, 2.32/12 and 2.59/12.
  Two `12`-first entrances at $4.3$ were unresolved at radius
  8. `long.py` extended the two streams separately with the
  strict margin $1/50000$, stopping by length 30 with a
  queue budget of 5,000 per case. All passed by length 21,
  about 2.20/15. Direct tests of the high entrance seams
  and the two short examples for repeat counts 0, 1, 2,
  plus the arbitrary-exterior bounds on both `3` digits,
  used at most .05/5 each.
* The loop projection `proj.py` compared both arms at 201,
  .04/5. Reading the first arm never returned to the
  singleton. Reading the second did and gave the stated
  primitive component. A paired pressure trial with
  (history,exponent) $(12,.511),(20,.513),(24,.515),(36,.517)$
  passed the first and hit the 5 second budget in the
  second. The remaining trials were not run.
* `estimate.py` used 45 floating iterations at $.512$ for
  one-stream history thresholds 5, 12, 21, 40 and 70, .23/5.
  The exact test at 24 and $.512$ took .15/7 and also found
  the projected odd return. The first retained checker before
  the polynomial step used 2.62/12. Earlier testing of its
  determinant-100 part used 2.28/10.
* `locate.py` used degree 8, 65 trial iterations and secant
  steps starting at $.512,.5123$, about 2.14/14. This gave
  an inaccurate trial near $.5121915215$. A degree 16 search
  with 125 iterations shifted the estimate to about
  $.51219164$. The directed degree 14 tests with 108 iterations
  certified the lower $.51219151$ and **failed** to certify
  the proposed upper $.51219154$, total 4.95/18. Both new
  directed tests at degree 15 and 120 iterations passed in
  3.52/9. Only the latter bracket is used.

A next question is whether a positive lower bound on the
dimensions of the rational fibers, independent of the scale,
also holds for many square denominators near $4.1$ and $4.3$.
The counting argument at $31/7$ requires projected dimension
above $1/2$, which fails for the specified exact graphs at the
other two levels. The finite separation of the rational heights
does not rule out gaps between them.
