# Checks and provenance

29 December 2026 UTC, base `6d0bf3462b1ded5bf97a93a36434437ecc2b9452`,
pinned upstream `3d149dc34f94e67fee0bd2a9a51642a9ba8fd537` unchanged.
The graph, rank and scale proofs are analytic. The specialization to
the Berstein range uses the linked earlier split and small-period
checks. For the question and the scope of the good-interval result
see [Erazo, Jeffreys and Moreira, Section 2.3](https://arxiv.org/pdf/2405.20581#page=11).
No priority assertion is intended.

CPU times below are user+system seconds / process CPU limit,
one process at a time in these probes. A separate interval
replay was already running. No external calculation.

## Preliminary orientation

The first comparison in the middle range used continued fractions
starting at .41, 40 repetitions and a length-20 inspection of periods
`113231 3313 2313 113232 331311 11321 2123 311132 1131 113211 11322`
(Python 3, .01+.01/3). I also revisited the earlier isolated split
tests at 4.16, 4.19, 4.2 and 4.216 with truncations 192 and 500
(`python3 -BS work/bands/pstudy.py`, .06+.01/4). Neither diagnostic
establishes an exit for all infinite tails. They motivated using
a **whole** shift at a spectral gap. Neither is used as evidence
for any assertion here.

## Examples

For phase selection, compare rotations of `1112122` and `112122`
with seven turns, and compare odd binary words of lengths 5,7,9
beginning and ending with 1, lexicographically above the reverse,
in periodic words with one 3, eight turns. The floating screen
required heights between 4.1273 (4.1274 for the second test)
and 4.2164 (4.216 for the second). Only the exact checks below
are used.

The initial classical test for a single high cycle at
$(2.98,2.991)$ failed its requested pattern through radius 16
(.05+.02/7). Raising $b$ to 2.997 achieved the requested pattern,
but a first restricted graph using all overlaps of length-49
vertices gave additional direct connectors (.03+.01/7,
inspection .04+.01/4). For example there was a first-to-third
connector skipping an actual visit to the second cycle.
In the final examples the allowed edges in those imposed graphs
are the length-50 factors, avoiding this extra choice.
The binary classical test continues to use all overlaps.

From the repository root with Python 3.12.2,

```sh
d=research/2026-12-29-countable
mkdir -p work/countable
(ulimit -t 3; python3 -BS "$d/check.py" > work/countable/new.json)
cmp work/countable/new.json "$d/example.json"
```

Generation .04+.01/7, replay .05+.02/3 identical.
An additional fractional enclosure (.02+.01/3) uses the function
`enclosure` in that script. With $J(w)$ its interval on 11 copies
of $w$, the integers below are the common floors after scaling
both endpoints of $3+J(v)+J(w)$ by $10^{24}$.

| $v$ | $w$ | Floor |
|:---|:---|---:|
|1121221|112122|4156031879791151289972273|
|11112113|11211113|4193052079812108573140585|

The remaining issue is whether an actual complete sublevel
graph can pass all three conditions, including the long
marked path, for any pair of thresholds. In the target,
a period in [the directed test](target.md) would be necessary.
The restricted examples leave substantial additional paths
untested for the full spectrum.
