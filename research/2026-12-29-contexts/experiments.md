# Checking the context and dimension bounds

29 December 2026 UTC. Base `5f064b17c73f6d9811797994a1413110965a827d`,
upstream `3d149dc34f94e67fee0bd2a9a51642a9ba8fd537` unchanged.
Local Python 3.12.2, no third-party packages. All commands use the
repository root. Exact checks use integer or rational outward bounds.
The analytic arguments in [fibers.md](fibers.md) need separate review.

## Replay

```sh
set -eo pipefail
d=research/2026-12-29-contexts
python3 -BS "$d/positions.py" | cmp - "$d/bounds.json"
python3 -BS "$d/dimension.py" | cmp - "$d/pressure.json"
python3 -BS "$d/dimension.py" --cross | cmp - "$d/residual.json"
```

All three passed. They took 1.00+.02/8, 3.77+.05/14, 4.25+.04/16
seconds (user CPU + system CPU / limit), respectively, for the first
complete computations of these files. The external vertex enumeration
in the two pressure computations is also available from `positions.py --graph`.
The cross-check shares the graph and the proposed polynomials, then
recomputes the residual using the [differential equation](../2026-12-28-rational-variation/bounds.md#3-a-second-computation-of-the-residual).
Its two entries are the minimum positive lower estimates on signed
residual numerators. It does not check the transfer argument again.

## Search log

Below, local names identify disposable trials, not extra dependencies.
For the earlier trial with ordinary states, $Q=2^{40}$ and the
individual three positions, `python3 -BS work/restart/est.py "$CACHE"`
took .03+.02/5 s. Its finite-word shapes are unsuitable as bounds on
infinite inward tails. The actual proof uses the graph including the
crossing at the center.

```sh
a=research/2026-12-29-nine-paths
w=work/nine-paths
for name in contexts findctx samplelow measure
do
  PYTHONPATH="$a:$w" python3 -BS "$w/$name.py"
done
```

* `contexts` used extremal digit strings of length 36 and the minimum
  of the two endpoint values for each continuation (.60+.03/7 s,
  repeated .59+.02/7 s). It suggested the 11 vs 10 split.
* `findctx` tried prefixes from state 1 reaching the extremal inward
  word in reverse, then the selected occurrence and an initial
  segment of the extremal future, with 2s on the outside.
  A first exploration with lengths 0–28 and 0–20 reached its 8 s
  CPU limit (7.97+.04 s, incomplete). Stopping at the first match
  below 4.31135005 with lengths 0–19 and 0–12 gave the ten rows
  (.60+.02/6 s).
* `samplelow` tried a second stem with up to five continuation digits
  then 2s (.69+.02/6 s). Subsequent checks with 2s and the common
  prefix `111111` from 16, including checks for accidental additional
  hits, took about .6–.8/5 s. The vertex and loop inspection was
  .53+.04/6 s, and checking the ordinary transitions .55+.03/6 s.
  `positions.py` separately certified all inequalities at $2^{-80}$
  resolution and the two-sided brackets.
* `measure` first encountered two different imports called `chart`.
  After separating them the degree-9 and 45-iteration tests gave
  $2/3<d_\varnothing<7/10$ (.89+.02/9 s). The final version uses a
  separate interpreter for the graph.

```sh
d=research/2026-12-29-contexts
w=work/contexts
python3 -BS "$d/positions.py" --graph > "$w/rows"
PYTHONPATH=research/2026-12-28-rational-variation python3 -BS "$w/power.py" "$w/rows"
PYTHONPATH=research/2026-12-28-rational-variation python3 -BS "$w/tight.py" "$w/rows"
```

Graph generation .52+.02/6 s. `power` used a secant estimate from
.66 and .70 at degree 10, successive iterates 115 and 116, and
verified bounds .6829931 and .6829933 at degree 17 with 164
iterations. Brackets at the 10th and 12th decimal places were
inconclusive (4.94+.02/12 s in total). With degree 24 and 310
iterations the first lower test at .682993240292 also failed to
certify positivity (2.16+.04/14 s). `tight` repeated the estimate
at degree 18 and iterates 200 and 201 (7.46+.02/10 s).
Only the resulting signed rational tests recorded above are used.

The open question for the central projection is whether one can
get every point of a specified interval, including exceptional
heights. The agreement of many families almost everywhere does
not give such a result.
