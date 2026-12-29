# History tests near the two height maxima

29 December 2026 UTC. Base `0b625fc60ad8a61f70b95212ee6b1506af59470f`.
Pinned verify-freiman-constant `3d149dc34f94e67fee0bd2a9a51642a9ba8fd537`.
Disposable Python 3.12.2 and GNU C++ 14.2.0 probes, `-O3 -std=c++20`.
All local. **INCOMPLETE**, floating point. No new interval here.

## Question

Starting with the [two periodic extremes](../2026-12-28-period-cap/README.md),
suppress a long occurrence of each, with more freedom than in the
[eleven-rule trial](../2026-12-28-run/README.md).
Suppose a prescribed arm is about to take one of the two forbidden
paths. Can the sum be recovered with a different prefix that lands
on an ordinary row? Which of the failures are consistent with the
intermediate chart visits that would have been necessary?

The first probes use a shape midpoint, test the first arm at the
specified word extended by 0.43, and split the opposite cylinder,
carrying the offers from paths that already diverged. Neither a
midpoint nor that continuation is required to be attainable.
Cancellation on very small cylinders was visible in `swap`.
`stable` measures distances from the common prefix. The later probes
remember both histories and allow the terminal after divergence only
with no pending old pattern and a bounded match of the new ones.
The opposite paths were additionally pruned in `prune`. These
heuristics do not verify the correctness of any pruning operation.

## Parameters and outcomes

Use the Hazel chart and rows in the
[rank cache](../2026-12-28-escape/README.md#7-再現).
In the first three runs use the following two strings from state 32.

```text
33113121321131211221
321131221121311231213
```

For `shift` start at states 33 and 8 respectively with the longer strings

```text
2313311312132113121122131123132313231
2313211312211213112312131133132313231
```

Drop the first `k` digits and move to that starting state.
Test opposite states 0–33 and both signs of `exp(m/ns)`,
`-3ns <= m <= ns`, diverging by length minus `2+ex` in the
remaining string. Run 2 multiplies the ratio by 20.
Rows give number of inputs and number with positive sixth field
(including stopped probes). CPU seconds are user times and limits.

|run|program|arguments|inputs|pending|seconds|
|---:|---|---|---:|---:|---:|
|1|swap|batch 8 0 5 9|13464|1080|.96/30|
|2|swap|batch 32 0|17544|99|3.64/23|
|3|stable|batch 18 0 5 9|29784|2343|1.88/28|
|4|stable|shift 0 2 3 6 12 12|26656|986|2.55/26|
|5|stable|shift 0 3 1 16|17680|144|1.74/26|

Here `batch ns k...` takes `ex=0`, `shift k... ex ns`.
In run 3 at offset 0 the two strings gave 4,903 and 4,963 successes
among 4,964 each, with 58 and 1 empty branches and 3 and 0
limit stops. At offset 9 the success counts were 4,437 and 3,999.
A four-input `SHOW=1` probe used .30/23 seconds.
The first `shift` generator failed with a syntax error, then was fixed.

For the other runs, augment the 10 rules with the two patterns.
Graph 9 uses the first two complete words above, graph 0 drops their
first nine digits and updates the starting states. For `100k+b` with
`k=6,9,10,11,12` take positions `12-k` through `21+b` (end excluded,
0-based) from the longer strings. The start states for 10–12 are
`30,30`, `17,17` and `33,8` respectively.
Use both signs of `exp(1.2m/ns)`, `-2ns <= m <= 2ns`.
`extra=1` ranges over all graph histories. The input offsets are now
applied after building this graph. The default cap was 20,000.
For instance the local pipeline was

```sh
w=work/surgery
PYTHONPATH=work/run:research/2026-12-28-period-cap python3 -BS "$w/graph.py" 1209 > "$w/g1209"
python3 -BS "$w/positions.py" 1209 4 1 3 5 6 7 8 |
  CAP=8900 MORE=9 SAFE=7 "$w/jump" "$CACHE" "$w/g1209" > "$w/v12"
```

|run|program|graph, ns, extra, offsets|cap, MORE, SAFE|inputs|pending|seconds|
|---:|---|---|---|---:|---:|---:|
|6|filter|9 6 0 0–6|20000, –, 6|23800|3|2.09/40|
|7|filter|9 3 1 0–5|9200, –, 6|44304|2579|3.85/40|
|8|prune|9 5 1 1–5|12000, –, 6|59640|421|4.86/40|
|9|mesh|8's remaining sample|5000, 13, 6|421|183|.99/25|
|10|jump|8's remaining sample|15000, 10, 6|421|3|.43/25|
|11|jump|909 3 1 1 3 5 6 7 8|8800, 8, 8|48360|19|4.21/45|
|12|jump|1209 4 1 3 5 6 7 8|8900, 9, 7|57460|2|5.36/40|

Runs 9–10 use fields 1–5 from `awk '$6>0'` on run 8, including
its rounded ratio. Run 9 hit the cap in 180 cases. `marks`
checked ordinary and partial chart incidence along reported opposite
paths from 3 and 8. Among the 421 in 8, 401 had at least six
consecutive missing visits before the last five digits. `jump` checks
plausible chart visits with at most eight digits per arm and 14 in
total, at most two terminal active digits after an interior cut when
the total exceeds eight, and a width test with .35 at lengths
5, 8, etc. The residual graph and the visit test are approximations.

Compiles took 1.36, 1.41, 1.52, 1.43, 1.49, 1.55 and 1.57 seconds
for swap, stable, marks, filter, prune, mesh and jump, capped at 19–23.
Fixed a stray slash and an identifier collision. The incidence probe
took .31/19 seconds. Local prototype names in this log identify runs,
not distributed verifiers.

The next question is whether one can cover the *entire preimage* of
an old hand by changing the last few digits, at the actual pair of
shapes and all angles. See [the next probes](../2026-12-29-backstep/README.md).
