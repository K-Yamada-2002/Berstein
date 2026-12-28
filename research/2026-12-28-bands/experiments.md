# Searches and independent inspection

28 December 2026 JST, base `1fd2dc46634592ba420322ee9ff78a64724cd981`,
upstream `3d149dc34f94e67fee0bd2a9a51642a9ba8fd537` unchanged.
All searches were local single-process computations with bounds on
depth, the threshold grid and/or CPU seconds. Temporary discovery
programs were in `work/crossings` and `work/bands`. Reproduction of
the positive results only requires the [checked files](README.md#replay).

## Period selection

[Earlier numerical trials](../2026-12-28-crossings/experiments.md)
sometimes recognized a spurious short period in the last few digits
alone. Testing depths up to 23 on the past and requiring three whole
copies in the 172-digit floating search gave candidates for both
types of split at 4.13, 4.131, 4.135 and 4.145. At 4.16, 4.19, 4.2
and 4.216 this test with a margin $10^{-14}$ did not resolve 1,2.
These statements refer only to the corresponding runs of `f3.py`.
In particular a small height margin below the cutoff does not
certify a failure.

Python 3.12.2 trials in `probe.py` and `new.py` used unit $10^{40}$,
prefix length 192, periodic context 42 and 24 further digits.
The starter code tried a margin of $10^{-18}$ at a finite end,
which left some later contexts unclassified even at past length
28. The next version tested three separate parts of the insertion.
For example, with the latter test, a period of length 64 appeared
at 4.1338 at the past of twenty 3s. This does not establish
uniform coverage over all pasts there. These commands visited 89
thresholds centered on consecutive thousandths and used the
indicated radii in billionths.

```sh
cd work/bands
python3 -BS probe.py 4.13 4.135 4.145 4.16 4.19 4.2 4.216 \
    4.129:4.13 4.13:4.13001 4.135:4.135000001
python3 -BS new.py 4128 4217 1 1000 10000 10
python3 -BS new.py 4128 4217 1 1000 10 18
```

| Radius | Max past | Both splits | Only 1,2 | Only 2,3 | Neither |
|---:|---:|---:|---:|---:|---:|
| $10^{-5}$ | 10 | 23 | 5 | 41 | 20 |
| $10^{-8}$ | 18 | 54 | 4 | 22 | 9 |

## Interval selection

The temporary C++17 programs were compiled with GCC 14.2 `-O3`.
All threshold bounds and lengths in the commands are in trillionths.
The per-band test was the one in [check.cpp](check.cpp), with depth
128, radius 32, lookahead 16 and the past-depth arguments below.

```sh
cd work/bands
./g 4127328000000 4216371000000 50000000 12 > w3
./g 4127328000000 4216371000000 5000000 12 > w4
./g 4127328000000 4216371000000 1000000 12 > w5
./scan 4127328000000 4216371000000 256000000 125000 12 > adaptive
./scan 4176480000000 4216371000000 256000000 125000 12 > a2
python3 -BS assemble.py 4216371000000 > pre
python3 -BS filter.py > final
```

The fixed grids finished in about 0.4, 4 and 21 CPU seconds,
respectively. Both splits passed on 334 of 1,781, 5,071 of 17,809
and 30,846 of 89,043 pieces. The adaptive search started with
blocks of 0.000256, halving to width $1.25\cdot10^{-7}$ as needed.
It kept a previously resolved split on both subintervals.
At a current width $w$ the past depth bound started at 12, decreasing
by one for each integer division of $w$ by 4 until below or equal
to the final width, with a floor of 7.

The first adaptive run reached its 145 CPU second limit.
Only the complete runs through 4.17648 were kept, 8,084 closed
bands. The second run from there to the upper end completed in
about 102 CPU seconds with a limit of 158. Intersecting the
successful regions for the two splits on each search, taking
their union over trials and merging contiguous regions left
14,548 bands. In the last partial block some endpoints were not
aligned. Rounding all bands **inwards** to the final grid and
dropping empty or single-point results gave
[bands.txt](bands.txt), SHA-256
`022b030c592f557e3436aff35dfbb96cbe65fb0f1f27a949d92f8043e84bec9f`.

A separate attempt `./add 10000000 18 < final` tried inserting
short bands at selected points of uncovered stretches. It reached
the 25 CPU second limit and none of it entered the certificate.
In studying periodic exits, a temporary `cycle.py` first took the
wrong off-diagonal entry for a phase starting with a 3, then used
a one-sided necessary inequality as if it were sufficient. Both
estimates were discarded. The verified programs below bound every
new site including at the join to all 2s.

## Checks

Both [replay commands](README.md#replay) completed with GCC 14.2
and Apple Clang 21.0.0, the latter with
`-fsanitize=undefined -fno-sanitize-recover=all`. The main traversal
took about 6.4 CPU seconds in GCC. The streamed inspection with the
Clang builds finished in about 10.6 seconds of wall time.
The outputs matched [report.txt](report.txt) and
[independent.txt](independent.txt), respectively. In the longest
band, with 14 pieces and 164 contexts, the second checker separately
rejected a missing initial part, a spurious exclusion, two altered
periods, a truncated stream and trailing data.

Open tasks include classifying the unresolved intervals and handling
periodic exits that require extra digits before the 2 tail. These
computations give no negative result about $L$, $M$, or existence
of a separator outside the recorded bands.
