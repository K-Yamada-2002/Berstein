# Searching for separators at a split

28 December 2026 JST. Initial base `dafa73c582528675f968a0e4647aa375523d80ce`,
continued on `1c682d82749c0498c274cea23d71f9a8bb4a432a`.
Upstream `3d149dc34f94e67fee0bd2a9a51642a9ba8fd537` unchanged.
Local single-process runs with Python 3.12.2.

## Exploration

The temporary programs in `work/crossings` kept two floating-point
intervals as in the [rational proof](separators.md#rational-verification)
with $J=[.263,.792]$. The first test in `pilot.py` took 64 digits
of the best surviving continuation and tried 2 padding at its end.
This often lost a height bound just at the join. The next trial
tried all final cuts within one even period of an apparently
periodic suffix. The period had to repeat twice and the observed
preperiod plus period could be at most 0.68 times the search depth.
Accept the padded word only at a margin greater than $5\cdot10^{-11}$.
The possible absence of a branch was also tested at the bounded depth.
If neither side of a split passed, prepend each possible past digit
and repeat up to the stated past length.

```sh
w=work/crossings
python3 -BS "$w/pilot.py"
python3 -BS "$w/find.py" 4124400 4217400 100 6
python3 -BS "$w/find.py" 4124400 4217400 100 10
python3 -BS "$w/fdeep.py" 4127300 4216400 100 9
```

The first three numbers are the initial threshold, exclusive
end and step in millionths. The last argument limits the past.

| depth | max period | past | samples | both | only 1,2 | only 2,3 | neither |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 56 | 20 | 6 | 930 | 271 | 31 | 393 | 235 |
| 56 | 20 | 10 | 930 | 296 | 34 | 374 | 226 |
| 172 | 64 | 9 | 891 | 400 | 57 | 326 | 108 |

All runs finished. The last took about 19.3 seconds with a 58 second
CPU limit. These are heuristic classifications at sample points.
There is no inference for neighboring thresholds, no exclusion
from failures and no certificate based on floating-point comparisons.

## Exact results

The two outer ranges required only short words. In the upper
1,2 row it was insufficient to use the restriction on the past
only for the first new 3. The next 3 with a free past gave an
upper bound near 4.21638911. Applying monotonicity to **every**
new 3 reduced the uniform bound below 4.216371. For the lower rows
the short-past choices worked at 4.1273 and were then retested
at 4.127328. The rational comparisons in [cuts.py](cuts.py) use
radius 20, 12 further digits for exclusion, and 16 periods for
checking the boundaries and periodic windows. The three commands
in the [verification instructions](README.md#verification) all
gave zero exit status and byte-identical output.

The [exact ranges](separators.md) and the [order consequence](README.md)
are independent of the sample. The unresolved middle range is
$[4.127328,4.216371]$. In particular, whether failure to reach
the constant 2 cycle forces a periodic component there is open
in this analysis.
