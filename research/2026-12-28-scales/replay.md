# Inputs and review status

Source Berstein `9eab430da914a1834c43b3521fc15499bee58829`,
upstream `3d149dc34f94e67fee0bd2a9a51642a9ba8fd537` unchanged.
Python 3.12.2, local processes, 57 CPU seconds per command.
All ten comparisons below completed with exact output equality.
An initial `diff -uq` attempt on the binary check used incompatible
output options and was rerun with `-u`. No mathematical conclusion
depends on that interrupted attempt.

```sh
rv=theory/verified
rf=research/2026-12-20-fiber
set -eo pipefail
ulimit -t 57
time python3 -B "$rv/check-full-fiber.py" research/2026-11-24-near-4p1/necessary-complete.json | diff -u "$rv/full-fiber-independent.json" -
time OPENBLAS_NUM_THREADS=1 python3 -B "$rv/check-full-fiber-pressure.py" "$rv/full-fiber-independent.json" 1024 | diff -u "$rv/full-fiber-pressure.json" -
time python3 -B "$rv/check-synchronous-fiber.py" research/2026-11-24-near-4p1/necessary-complete.json | diff -u "$rv/synchronous-fiber.json" -
time python3 -BS "$rf/check.py" | diff -u "$rf/check.json" -

time python3 -BS "$rv/check-binary-pressure.py" | diff -u "$rv/binary-pressure.json" -
time python3 -B "$rv/check-410-lower.py" research/2026-12-25-fiber-410/inner.bans | diff -u "$rv/410-lower.json" -
sa=research/2026-12-28-slices
m=research/2026-12-28-components
ip="$rv/2026-12-27-pressure-support"
time python3 -BS "$sa/guards.py" | diff -u "$sa/guards.json" -
time python3 -BS "$m/four.py" | diff -u "$m/four.json" -
time python3 -BS "$ip/check_independent.py" | diff -u "$ip/independent.json" -
cf=research/2026-12-25-fiber-410
time python3 -B "$cf/audit_guards.py" "$cf" | diff -u "$cf/audit-guards.json" -
```

The checks cover the finite equality graph, its pressure and
return witnesses, the binary and inner pressure inequalities,
the interior guards, and the cuts used for the separate general
result on typical Markov values. In particular the synchronous
receipt gives state 94, loops and separated cylinders used in
[prefixes.md](prefixes.md). These runs do not certify the
analytical arguments.

The main external input to (2) is Frédéric Naud,
[Expanding maps on Cantor sets and analytic continuation of zeta functions, Definition 2.1 and Theorem 2.3](https://numdam.org/item/10.1016/j.ansens.2004.11.002.pdf#page=6).
We use the [previously reconstructed logarithmic count](../../theory/verified/short-window-410.md),
including its check of non-local integrability, parity and
uniformity on terminal survivors. The moving-cap argument
uses the [finite-word approach of this draft](../2026-12-28-absolutely/README.md).
The stronger assertion of a single asymptotic derivative profile
in [proposal 134](https://github.com/K-Yamada-2002/Berstein/pull/134)
is not an input. No program from a pending external pull request
was executed.

The unresolved issue for Berstein is to eliminate individual
intervals from the exceptional cover. The stated power estimates
alone allow gaps even in every sufficiently small neighborhood
of $q$. A separate analytical question is whether the positive
upper and lower constants can be replaced in the derivative
estimate by one limiting coefficient.
