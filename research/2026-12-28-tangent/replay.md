# Source boundary and exact checks

Source `6646ec51b6ba8c3ea468bef340f393a33df31653`,
upstream `3d149dc34f94e67fee0bd2a9a51642a9ba8fd537` unchanged.
The [original profile proposal](https://github.com/K-Yamada-2002/Berstein/blob/c44a2df4b09d279c50dedd4b72c3fb8ed66b6523/research/2026-12-25-revisable/profile/README.md)
asked for local $L^1$ convergence. We follow its weighted
stopping and suffix comparison with a common coefficient
for the two path parities. In particular the formulas for
the cutoff and the residue comparison originate in
[paths.md](https://github.com/K-Yamada-2002/Berstein/blob/c44a2df4b09d279c50dedd4b72c3fb8ed66b6523/research/2026-12-25-revisable/profile/paths.md)
and [renew.md](https://github.com/K-Yamada-2002/Berstein/blob/c44a2df4b09d279c50dedd4b72c3fb8ed66b6523/research/2026-12-25-revisable/profile/renew.md).
The [reviewed logarithmic transform](../../theory/verified/short-window-410.md)
uses Frédéric Naud, [Definition 2.1 and Theorem 2.3](https://numdam.org/item/10.1016/j.ansens.2004.11.002.pdf#page=6),
after checking the non-local integrability hypothesis.
No pending external PR code was run.

This proof first fixes an upper ceiling for the whole window.
The exact independent end-law formula, the local total variation
comparison and the uniform smoothing in rescaled coordinates
replace the earlier proposed use of a periodic measure whose
weights and maxima vary inside that window. The exponential
period estimates, the smoothing arguments and the limiting
passages require analytical review. The checks below do not
validate the analytical assertions.

## Reproduction

Python 3.12.2. The ten comparisons passed on one local process
at a time with a 57 CPU second cap.

```sh
set -eo pipefail
ulimit -t 57
rv=theory/verified
rf=research/2026-12-20-fiber
gr=research/2026-12-28-tangent
time python3 -BS "$gr/check_coefficients.py"|diff -u "$gr/coefficients.json" -
time python3 -BS research/2026-12-28-ceiling/check_arms.py|diff -u research/2026-12-28-ceiling/arms.json -
time python3 -BS research/2026-12-28-periods/check_cuts.py|diff -u research/2026-12-28-periods/cuts.json -
time python3 -B "$rv/check-full-fiber.py" research/2026-11-24-near-4p1/necessary-complete.json | diff -u "$rv/full-fiber-independent.json" -
time OPENBLAS_NUM_THREADS=1 python3 -B "$rv/check-full-fiber-pressure.py" "$rv/full-fiber-independent.json" 1024 | diff -u "$rv/full-fiber-pressure.json" -
time python3 -B "$rv/check-synchronous-fiber.py" research/2026-11-24-near-4p1/necessary-complete.json | diff -u "$rv/synchronous-fiber.json" -
time python3 -BS "$rf/check.py" | diff -u "$rf/check.json" -

time python3 -BS "$rv/check-binary-pressure.py" | diff -u "$rv/binary-pressure.json" -
time python3 -B "$rv/check-410-lower.py" research/2026-12-25-fiber-410/inner.bans | diff -u "$rv/410-lower.json" -
cf=research/2026-12-25-fiber-410
time python3 -B "$cf/audit_guards.py" "$cf" | diff -u "$cf/audit-guards.json" -
```

The [coefficient test](check_coefficients.py) uses the repository's
reconstruction with the list of 39 bans as input. The 202 accepted
seeds give 519 decorated entries. Breadth-first traversal keeping
left length parity reaches all 1,912 state-parity combinations.
For one path to each, the program checks deterministic parsing,
the matrix identity, denominator comparison and deletion of a
final left letter. It then checks both formulas in (4) at three
pairs of residual arguments by rational arithmetic
([5,736 pairs of tests](coefficients.json)). This samples the
identities proved symbolically, including the sign used for
each orientation. It does not truncate the limiting sum in
the theorem.

The next unresolved issue for Berstein is how to turn control
outside an exceptional cover into control of individual points,
or to certify a specific open hole. Positive powers with no
numerically effective constants, even with coincidence of the
two limiting coefficients, do not achieve this.
