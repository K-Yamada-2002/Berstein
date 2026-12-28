# Checks, parameters and incomplete trials

28 December 2026 UTC. Same source commits as [the statement](README.md).
Single-process local runs. Discovery files were in `work/departures`.
For the proof use the fixed replay in the statement.

## Exploration

First rechecked the four pasts in `python3 -BS work/bands/pstudy.py`
(.06 + .01 CPU seconds, limit 6). For example at 4.16 the estimated
slack for the two insertions was only about $6.3\cdot10^{-19}$
and $3.7\cdot10^{-19}$. This motivated selecting a threshold
range separately for each prescribed periodic past.

The local C++17 trials used GCC 14.2 with `-O3 -Wall -Wextra`.
Compile limits 20 seconds. CPU times include system time in the
table. Period range endpoints were inclusive.

```sh
w=work/departures
"$CXX" -std=c++17 -O3 -Wall -Wextra "$w/$exe.cpp" -o "$w/$exe"
(ulimit -t "$cap"; time "$w/$exe" "$first" "$last" > "$w/$run.log" 2> "$w/$run.err")
```

|Program|Range|Build CPU|Run CPU / cap|Outcome|
|---|---|---:|---:|---|
|try|1–9|1.17|.25 / 24|39 unresolved|
|test2|1–12|1.02|3.20 / 45|4 unresolved of length 9 and 24 of length 11|
|test3|1–12|1.18|7.90 / 24|all passed|
|color|8–14|1.23|1.79 / 22|strict cut on every single-parity case in the central range|
|color|16|same|11.83 / 26|same|
|apex|1–14|1.16|4.38 / 45|4 unresolved|
|apex|15|same|29.88 / 55|31 unresolved|
|allcolor|1–16|1.22|18.09 / 39|single-parity cases on $[4.1,4.312]$ passed|
|second|1–16|.65|3.89 / 45|independent enumeration, two insertions of length 1|

`try` adapted the [previous band code](../2026-12-28-bands/check.cpp)
with 128 digits, periodic past length 32 for prolonging the comparison
and lookahead 16. It searched the whole height range above the
periodic maximum. The trace of `13232` showed end effects at the
last two letters. `test2` used 256 plus 24 letters and 40 and 24
for the two context parameters. `test3` allowed a searched ending,
accepted a periodic part once the comparison covered the required
length, and retried at 1024 digits. `apex` searched for a direct
exit starting 30000 grid units higher, multiplying the increment
by 10000 if needed, then subdivided only the initial part. It used
144 plus 24 digits with a fallback at 1440 plus 24. The two
`color` checks considered only strict descent. `second` tested
added words through length 4 before the final simplification.

The auxiliary trace build took 1.16 CPU seconds and
`trace 0 0 13232` took .01, limit 8. Additional exploratory Python
commands with Python 3.12.2 were

```sh
b=work/bands
PYTHONPATH="$b" python3 -BSP "$w/details.py" "$w/t1.err" 6
PYTHONPATH="$b" python3 -BSP "$w/reset.py" "$w/t1.err" 5
PYTHONPATH="$b" python3 -BSP "$w/reset.py" "$w/t2.err" 4
python3 -BS "$b/cycle.py" 33132231 13232231 12322313
PYTHONPATH="$b" python3 -BSP "$w/reset.py" "$w/apex.err" 4
python3 -BS "$w/deeper.py" "$w/apex.err" "$w/fifteen.err"
```

CPU times .16, .26, .23, .69, .22 and 2.11 seconds with limits
15, 12, 9, 9, 10 and 35. The first two scripts preceded creation
of a same-named local import. A subsequent trial without `-P`
stopped at that import (.03 seconds, limit 8). The displayed
commands give the intended search path. `details` tested the
extreme prefix under old constraints, `reset` also considered
dropping those constraints. `cycle` gave trial departures of
length up to 8. `deeper` resolved all 35 deferred words using
grid denominator $10^{60}$. No failed bounded trial supplies
a negative result.

## Proof runs

The [complete C++ pass](cases.txt) and [fine pass](fine.txt) took
44.14 + .09 and 2.10 + .10 CPU seconds (limits 92 and 13).
The [parity pass](parity.txt) took 3.89 + .01 (limit 20).
GCC compilation took .84 + .26 and .32 + .24 seconds (limit 20).
The first pass records `immediate` for direct central-range tests
after excluding binary words, heights already above the range and
single-parity cases already certified by strict descent. `tests`
counts the remaining periods, `finer` the subset passed on to
Python. The subdivision counters are diagnostic, including work
on any subsequently deferred words. A line `defer` names the
entire period for rechecking.

Apple Clang 21 with the additional flags
`-fsanitize=undefined -fno-sanitize-recover=all` took .55 + .34
and .38 + .32 seconds to compile, then 68.99 + .17 and 5.93 + .02
seconds to run. Limits 20 and 176 for the main build and test,
24 for the other checks. The Python run on this second input
took 2.01 + .08 seconds. All three outputs compared byte-for-byte
equal. No sanitizer diagnostics. The counts by length from the
two different algorithms were also compared for the two parities.
