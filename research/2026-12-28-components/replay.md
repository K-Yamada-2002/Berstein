# Inputs and replay

The base is `329730c50804979950e9892cc57b6ff54635f202` with the
pinned verifier `3d149dc34f94e67fee0bd2a9a51642a9ba8fd537`.
Python 3.12.2 on a local workstation. No input is downloaded.

```sh
set -eo pipefail
p=theory/verified
c="$p/2026-12-27-pressure-support"
n=research/2026-12-28-conjugates
m=research/2026-12-28-components
python3 -BS "$p/check-binary-pressure.py" | diff -u "$p/binary-pressure.json" -
python3 -BS "$c/check_independent.py" | diff -u "$c/independent.json" -
python3 -BS "$n/examples.py" | diff -u "$n/examples.json" -
python3 -BS "$n/join.py" | diff -u "$n/join.json" -
python3 -BS "$m/four.py" | diff -u "$m/four.json" -
```

All five comparisons passed. The first two supply the strict binary
and three-digit pressure bounds at $11/20$, ternary cut words, the
two restricted ranges and bounds on the heights in the bridges.
The third checks the radicals of 15 previously proved endpoints.
The fourth checks the joins at radius 17. In the preliminary search
over exit words of length 0 through 5, the empty word sufficed in
each direction at phase 0 or 1. The published replay tests just those
immediate exits.

The last comparison tests the closed hull $[1/5,5/6]$, local bans,
quaternary exits using 32 following 2s, 149 comparisons for the
forced prefixes, five sets of successors and the pressure bound
at $18/25$ on 128 bins with 80 iterations and unit $10^{12}$.
An initial strict test of hull inclusion failed because
$F_1(1/5)=5/6$. Closed invariance is sufficient and is checked.
In the preliminary floating point choice of exponent, 100 bins
and 80 iterations gave a maximum upper estimate above 1 at 0.715
and below 1 at 0.72. Only the final integer bound is used.
Powers are rounded out by integer comparisons after clearing
denominators. All cuts and all support implications are proved
in the two accompanying notes.

The proof does not exclude a flat interval of arm dimension within
the Berstein range. A remaining structural question is whether
the restriction to simple nonprincipal cycles extends beyond
the two ternary ranges. The numerical interval registry is unchanged.
