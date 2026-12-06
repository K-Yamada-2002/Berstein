# Exact points in the fixed 111321 / 121331 root below the uniform floor

These are four isolated values, not a connected inclusion. The two
shorter constructive witnesses are archived in `short-points.ndjson`.
Each obeys the original six bans separately along the arms, with the
same intentionally exceptional marked block. The additional bans in
the discovery command are also optional stronger properties of the
particular found witnesses.

At x = 398/91 the following outward preperiods and periods suffice:

| arm | preperiod | period |
|---|---|---|
| left | 1113212311121121231111111211311212213 | 11212213 |
| right | 1213311111121111311221111331221311212 | 21311212 |

Their primitive polynomials have respectively coefficients
`(46027306004780009,-58836586611902248,18802664247720512)` and
`(46027306004780009,-67612056258372502,24829772521395137)`.
Substitute right tail `125/91 - z` in the second polynomial and
clear denominators; the primitive polynomials agree. Finite rational
cylinder enclosures isolate the same branch from the quadratic vertex.
This proves central height exactly 398/91. Radius-32 rational
enclosures at every possible transient and periodic type bound the
noncentral heights by 4.281136 and the explicit seam by 4.288855,
both strict. Infinite concatenation along the checked seam and
growing marked blocks proves L, not just M.

The verified other heights are 2891/661 ≈ 4.373676248108926,
12395/2834 ≈ 4.373676781933662, and 269799/61687 ≈ 4.373676787653801.
The last uses W25. Its lasso is long (total 119,457 digits);
regenerate it with the pinned rational-state generator rather than
relying on a printed floating-point value. Recheck all positive
records with the independent polynomial and radius-32 tools.

```sh
P=../2026-12-01-rational-state
python3 "$P/audit_rational_lasso.py" short-points.ndjson
python3 "$P/point_guard.py" short-points.ndjson 32
B=1313,21312,311131213,312131113,3131,131212131
python3 "$P/rational_cf_product.py" 269799/61687 "$B,3132312121311131212132313" 111321/121331 170000 > witness.ndjson
python3 "$P/audit_rational_lasso.py" witness.ndjson
python3 "$P/point_guard.py" witness.ndjson 32
```

The other tried rationals are controls; hitting a graph-search cap
is not an exclusion. No finite list, including these points, proves
an interval.
