# Discovery record

30 December 2026 UTC. First diagnostic base
`442cd4f374b579f0eb48222303e4796027df8729`, later base
`a246950f3e78a2d67ed289dd7f57efc58885ed6d`, upstream
`3d149dc34f94e67fee0bd2a9a51642a9ba8fd537` unchanged.
The scratch files under `work/greedy` are not proof inputs.
The final lists are rechecked from the two pinned sources
by [the replay](README.md). Timings give user+system CPU
seconds and the CPU limit, single-process trials. All C++
exploration here used `clang++ -std=c++17 -O3`. The executable
name is the basename of the scratch source without `.cpp`.

## Diagnostic prefix lengths

`diag.cpp` included [the old checker](../2026-12-28-bands/check.cpp)
with the old main renamed, using `-I research/2026-12-28-bands`.
It tried both splits at a threshold interval and extended the
past up to the given depth, printing the first 5,000 failures
at most per split. Upper thresholds use an additional $10^{-18}$.
`why` printed the first one with its prefix. `long` used
$(R,H,K)=(40,768,24)$ instead of $(32,128,16)$ and stopped at
five failures. `peak` printed near-threshold sites on the first
failure of each split. The input lines are
`lower upper maxPast`, endpoints in trillionths. Let the six
centers be 4.1336, 4.1337, 4.1338, 4.134, 4.2075, 4.15375 in
that order. Numbers 1 through 6 in the table refer to this list.

|Executable|Build|Centers, radius in input units, past|Run|Observation|
|---|---:|---|---:|---|
|diag|.54+.38/12|1–6, 0, 18|.85+.00/9|frequent failure to see a final repetition|
|why|.50+.07/10|2–3, 0, 18|.00+.00/4|initial sample only|
|long|.51+.06/9|1–6, 0, 21|.06+.00/9|1,2 passed both, other joins unresolved|
|long|same|3, 0, 31 and 4–6, 0, 32. Also 1–4, 1, 27|.07+.00/5|of the padded windows only 2 passed|
|long|same|3, 0, 31|.00+.00/5|join still unresolved|
|long and why|same|3, 0, 31|.01+.00/2 and .00+.00/2|comparison of first prefixes|
|peak|.60+.41/9|3, 0, 31|.01+.00/4|at 1,2 the near-threshold sites were 4 and 1 counting from zero|
|long|same|2, $2^j$, $1\le j\le16$, 27|.09+.00/9|passed through 2048|
|long|same|1, 0 and $2^j$, $0\le j\le11$, 27|.06+.00/7|only radius zero passed both|
|long|same|1,2 single-sided widths 1,10,100,1000,2000,3000,4000,5000,8000,10000, past 27|.22+.00/7|no pass for 1, both directions through 2000 for 2|

A separate largest-interval enumeration on the old data took
.02+.01/3. The initial unresolved range of maximum length was
$[4.13335525,4.134048875]$ with endpoints already classified.

## An independent pressure trial

The scratch file `inner.cpp` extended the prior `fast.cpp` in
`work/split-bounds`, with a candidate interval for inward moves.
Reading a digit $k$ exchanged its two sides under $1/x-k$.
At a split the far child was used to release one of the two
sides, and the tests used endings $2^\infty,12^\infty,32^\infty$.
This was exploratory. No dimension claim uses this code. The
exponent .04 in [the new gap estimate](../2026-12-30-local-dimension/gaps.md)
uses the **previously completed** bracket computation.

```sh
w=work/greedy
clang++ -std=c++17 -O3 -Wall -Wextra "$w/inner.cpp" -o "$w/inner"
H=42 D=24 EXTRA=8 LIMIT=55 MAX=23 FIRST=1400 JUMP=5 \
  "$w/inner" 1 32 4133355250 4134048875 10000000
export H=40 D=22 EXTRA=5 LIMIT=29 MAX=20 FIRST=1400 JUMP=6
for d in 28 32
do
  "$w/inner" 1 "$d" 4133355250 4133360250 1000
done
"$w/inner" 1 32 4133355250 4134048875 40000
```

Compile .36+.36/9. First trial 8.98+.02/9, stopped by CPU
limit. Two small tests completed .31+.00/5 and .36+.00/5,
with just split 1,2. Last trial 11.98+.01/12 stopped after
the complete pieces through 4.13355525. Neither interruption
is an exclusion.

## The first new bands

`product` used $(32,288,16)$ with no extra lookahead at the
end of the prefix. It traversed past suffixes and threshold
subdivisions, skipping already failed cells with a successor
array. It tried past refinement before subdivision up to a
start parameter when the incoming fraction width exceeded five
times the height span. At minimum width it extended the past
up to the full depth limit. Build with `-Wall -Wextra` took
.45+.37/9. The command was
`$w/product 4133355250000 STEP COUNT 14 START 256` in trillionths.

|Step|Count|Start|CPU|Result|
|---:|---:|---:|---:|---|
|125000|5549|7|11.99+.01/12|CPU limit|
|125000|128|7,1,3,5,9|.32+.00/7, .11+.00, .08+.00, .09+.00, .68+.00 each /4|one passing cell in each trial|
|125000|5549|3|3.27+.00/12|858 passing 1,2 and 35 passing both|
|12500|55490|3|35.78+.05/61|15,171 passing 1,2 and 2,306 passing both|

The union gave 723 bands on merging adjacent cells. The added
two deeper tests at 4.1336 and 4.1337 use a unit of $10^{-15}$
in the final files. For 4.1336 trying both sides by one such
unit remained unresolved on the upper side, .01+.00 and
.00+.00/8. Kept the closed interval on the lower side.
The interval at 4.1337 uses 2048 trillionths on each side.

Build CPU for `normal` search and inspection .40+.35 and
.40+.05, for `long` .37+.04 and .44+.05, all /8.
Using the replay commands on just these lists gave 1.32+.00
and .75+.00/22 at `normal`, .01+.00 and .01+.00/8 at `long`.
The first had 1,546 pieces, 41,412 contexts, 2,631 exclusions
and 8,186,520 comparisons. The second had 4, 208, 29 and
106,915 respectively. Counts agreed with inspection built with
`-O2 -fsanitize=undefined -fno-sanitize-recover=all`. Running
the main counts, then building the instrumented inspection,
then the two parts of the pipe again used respectively
1.30+.00/18, .43+.32/10, 1.40+.00/24, 1.17+.00/24 and
.01+.00/18, .45+.05/10, .01+.00/24, .01+.00/24.
At this point the first version of `total.py` took .03+.01/4
and gave a maximum remaining length of .000527375.

## Subdividing the remaining long ranges

For the local `divide.cpp`, build with `-I work/greedy/MODE-check`
including the generated `check.cpp` with the old main renamed.
`$w/MODE-go TARGET LEVELS PAST < current` reads the two endpoints
of each input interval. Units are $10^{-15}$. For $[a,b]$ longer
than target $T$, put $l=a+T/2,h=\min(a+T,b-T/4)$, replacing
them by $b-T,a+T$ for length below $1.5T$. On levels
$k=0,\ldots,\mathrm{LEVELS}-1$, subdivide the middle 80 percent
of $[l,h]$ into $2^k$ equal parts, testing their centers left to
right. The implementation uses integer
$l+\lfloor y/10\rfloor+\lfloor8y(2i+1)/(10\cdot2^{k+1})\rfloor$
where $y=h-l$ and $0\le i<2^k$. Test symmetric radii 6000000,
250000, 10000, 250, 5, then 1 on subsequent levels. Keep the
first pass of both splits (2,3 first), recursively doing the same
in each remaining part. A failure just leaves the interval for
another trial. Whole complements in the table were processed
longest first, and failure lists in order of output.
The first complement uses the two initial lists above and
the previously recorded bands. Each later complement includes
all preceding successes.

|Run|Mode|Input|Target in reals|Levels|Past|CPU|New bands|Unresolved pieces|
|---|---|---|---:|---:|---:|---:|---:|---:|
|p1|normal|complement|.0001|5|14|1.27+.00/12|60|15|
|p2|long|p1 misses|.0001|6|23|2.30+.00/20|25|4|
|p3|normal|complement|.00002|4|14|8.11+.02/32|710|179|
|p4|long|p3 misses|.00002|5|24|22.39+.03/44|365|52|
|p5|long|first three p4 misses|.000085|8|27|1.72+.00/16|0|3|
|p6|deep|p4 misses|.00002|5|23|5.81+.02/24|64|39|
|p7|deep|complement|.00005|7|27|1.89+.00/16|23|0|
|p8|extend|complement|.00001|4|14|13.25+.04/42|1602|626|
|p9|deep|p8 misses|.00001|4|24|25.12+.05/66|412|291|
|p10|extend|p9 misses|.00001|6|14|8.25+.01/26|268|100|
|p11|deep|p10 misses|.00001|6|27|17.53+.05/42|152|18|
|p12|384, guarded|p11 misses|.00001|7|27|4.94+.01/27|35|6|
|p13|exit|p12 misses|.00001|8|27|1.38+.00/23|16|0|
|p14|exit|complement|.000009999999999999|7|27|.02+.00/12|7|0|

p10–11 used `points.cpp`, the middle 90 percent
($\lfloor y/20\rfloor$, $9/10$ instead of $1/10,8/10$)
with all radii one unit. From p12 onward use units of $10^{-18}$,
the middle 92 percent with the same floor convention
($\lfloor y/25\rfloor$, $92/100$), always radius one new unit.
p12 used `tiny.cpp` with the same settings as `exit` but without
the extra outgoing digit. p13–14 used `closing.cpp`.
For the final inputs multiply earlier integer endpoints by 1000
and sort all pairs within their respective modes. 1–11 use
their named modes, 12–14 use `exit`. There were seven intervals
of length exactly $10^{-5}$ after p13.

Builds of `divide.cpp` under `normal,long,deep,extend`
used .41+.37, .42+.08, .36+.04, .39+.07 respectively,
all /8. `points.cpp` with `extend,deep` used .38+.33 and
.40+.08/9. `tiny.cpp` took .44+.35/9. `closing.cpp` took
.37+.04/9. Builds of the two uninstrumented generated programs
for `extend` used .38+.09 and .38+.04, for `deep` .35+.04 and
.38+.04, for `exit` .39+.36 and .38+.05, all /8.

## How the two changes were selected

After p5, on the three difficult subintervals we used `peak`
with past 27 at 4.1418666875, 4.131400125, 4.2120484375
(.00+.00/6). It reported no final repetition on split 1,2.
`xl` used $(48,4096,26)$ and showed the last 40 digits instead
of the first 34. Build .51+.38/9, test .04+.00/9. In all three
cases the suffix appeared periodic except for a few final
digits. At $(40,768,24)$, requiring 24 **additional**
digits after the prefix passed both splits at those three
points and 4.1337. A joining test at 4.1338 remained unresolved.
This was `guarded`, build .51+.07/9, run .03+.00/9.

Two smaller trial searches used the 144-digit setting with
16 additional digits. `pilot 4133355250000 125000 5549 14 3 256`
gave 11 cells, .47+.37/9 build, 1.71+.02/9 run. `mult 29 14 3`
tried the product search on every 29th original unresolved
interval in ascending order starting with the first, using
125000 trillionths per cell in chunks of 256. It passed 130
of 12,852 cells, .43+.09/9 build, 4.03+.00/15 run.
These diagnostic outputs are not carried separately into the
final lists.

At p11 and p12 misses we read the diagnostic at the midpoints
rounded to trillionths with `guarded` and past 27. Limit 6,
first timing measured only the input conversion (.00+.00),
second .03+.00. The first had 32 join and 6 ending flags
on the sampled proposals, counting both alternatives.
The second showed ending flags for the periods `33132132`
and `33132231` and some rotations. Compare the
[earlier distinct entry and departure costs](../2026-12-28-odd-lock/README.md).
In `python3 -BS work/greedy/ends.py` we tried each phase
after seven periods, starting the past with another seven,
extending by breadth first search to depth 14, stopping above
4,000 candidates per level. It used inward rational intervals
and the same all-2 enclosure, .11+.01/6. The first word at
4.127385 and at 4.12739 through 4.12743 in steps of .00001
admitted the extra 3 after four digits. For the second word
at 4.17516 an extra 1 after five digits worked, and for
4.17517 to 4.17520 by .00001 an extra 3 after four worked.
These are ending tests only. The final program tries all
phases for its tested periods and validates each proposed
ending independently.

## Final replay

Apple Clang 21.0.0, undefined-behavior sanitizer and commands
in [the replay section](README.md#再現). Compilation limits
10 seconds individually, search and inspection limits 44
each. All completed with exit 0. The check of the union took
.03+.00/5. The two generated programs use the respective
rounding systems of the old search and the independent checker.

|Mode|Build search|Build inspect|Search|Inspect|
|---|---:|---:|---:|---:|
|normal|.45+.08|.43+.05|3.90+.00|2.31+.01|
|long|.45+.06|.46+.05|3.80+.00|1.96+.00|
|extend|.43+.05|.43+.04|3.48+.01|2.21+.01|
|deep|.47+.06|.42+.05|6.42+.01|3.23+.01|
|exit|.45+.06|.43+.04|.53+.00|.31+.00|

The principal issue for this method is to handle variation
of the join with both the infinite past and the threshold.
Increasing just the period length is insufficient. This
experiment does not decide any of the remaining ranges.
