# Trial and verification record

28 December 2026 UTC. Same commits as [the theorem](README.md).
The exploratory files were local to `work/split-bounds`. Only
the final fixed checker and pressure script enter the proof.

## Discovery

GCC 14.2 with `-std=c++17 -O3`. For each exploratory executable
the pattern was

```sh
w=work/split-bounds
"$CXX" -std=c++17 -O3 "$w/$exe.cpp" -o "$w/$exe"
(ulimit -t "$cap"
 time H="$h" LIMIT="$limit" MAX="$max" FIRST="$first" JUMP="$jump" \
    "$w/$exe" "$d" "$arg" 4127328000 4216371000 "$step")
```

`split` and `next` used floating point weights with `arg` equal to
twice the exponent. An unused accumulator of widths in the preliminary
code could also overflow in large trials. No output of these versions
is used as a certificate. `next` continued through necessary singletons
at the softer depth limit. `rational` and later versions took `arg`
equal to the denominator of the exponent, with numerator 1. `rr`
removed the unused accumulation and relaxed an early return on
large first estimates to apply only for horizons under 16.
`fast` charged the budget only where multiple letters were possible
and made the corresponding early return apply below horizon 14.
The final checker fixes the settings of `fast`. Build CPU seconds
including system time were 1.16, 1.13, 1.17, 1.00 and 1.16 respectively,
with limits 16, 16, 16, 15 and 16.

Default step $10^7$ in units of $10^{-9}$. Default maximum past
length 17, subdivision depth 42, lookahead 10, bridge length 22
plus 6 with a cap of 500. `FIRST` is in units of .001, `JUMP`
is the first nonzero depth tried. A dash means unused.

|Run|Code|Split index and arg|H, limit, max|First, jump|CPU / cap|Status|
|---|---|---|---|---|---|---|
|test1|split|1 .12|12 400 17|–|.02 / 17|unresolved at `33313311323321233`, step 90000000|
|test2|split|1 .10|24 1600 17|–|7.34 / 24|finished|
|test3|split|2 .08333333|28 2100 17|–|19.99 / 23|finished|
|next1|next|1 .10|27 640 17|–|1.39 / 17|finished|
|next2|next|1 .08333333|28 210 17|–|15.38 / 23|finished|
|rat1|rational|1 25|30 220 19|1210 10|.38 / 48|unresolved near 4.12785369684|
|rat2|rr|1 25|30 220 19|1290 10|42.02 / 42|exit 152 after 4.167328|
|rat3|rr|2 25|30 150 21|1400 10|31.02 / 31|exit 152 after 4.147328|
|fast1|fast|1 25|30 40 22|1400 4|36.04 / 88|180001 leaves|
|fast2|fast|2 25|30 40 22|1400 4|5.78 / 135|54994 leaves|

After `test1` the following short diagnostics used limit 14 seconds.
Of the restricted trials only `H=10` was unresolved (about .01 CPU
seconds apiece). The last command finished at 13,997 leaves in
.48 CPU seconds.

```sh
for h in 10 13 16 20 24 30 41; do
  VERB=2 H="$h" LIMIT=1900 D=23 "$w/split" 1 .12 \
    4127334960 4127334961 1 33313311323321233
done
H=21 "$w/split" 1 .12 4127328000 4216371000 90000000
```

For pressure, `PYTHONPATH=research/2026-12-28-components python3 -BS "$w/cutoff.py"`
took 9.87 + .03 CPU seconds under a limit of 16. It extended the
wider arm at a central 3 up to total length 7, 9 or 11 with exterior
$[1/4,4/5]$, removing unnecessary outside digits from the left and
then the right at a violation. It tested the resulting lists and
their reversals, removing words containing a shorter ban. The
initial exponents for 4.216372, 4.31158 and 4.127329 were .677,
.696 and .665, decreasing by .002 until the check stopped. We kept
two lists and tested intermediate exponents with the published script.
A failed pressure check gives no lower bound.

## Final runs

The [replay commands](README.md#replay) with GCC 14.2 took
.66 + .26 seconds to compile and 41.66 + .09 seconds to run (limit
100). The output contains cumulative totals for each split index.
The three depths are maximum past length, maximum threshold
subdivision count and highest accepted soft horizon. The fixed
run matched the two exploratory integer runs for all reported
counts in common. A second build with Apple Clang 21 and additional
flags `-fsanitize=undefined -fno-sanitize-recover=all` took
.37 + .34 and 93.29 + .18 seconds respectively (limit 164).
Its output compared byte-for-byte equal, with no sanitizer error.
This is the same algorithm under two compilers. Python 3.12.2
pressure verification took .49 + .01 seconds (limit 10).
