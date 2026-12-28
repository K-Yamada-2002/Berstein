# Choosing entries that permit more than one separator

28 December 2026, base `1d197372a91a7bb0a8f49e8d267395bf9f0f2581`.
The pin `3d149dc34f94e67fee0bd2a9a51642a9ba8fd537` was unchanged.
Local bounded single-process commands with Python 3.12.2, GCC 14.2
and Clang with undefined behavior sanitization. Scratch references
below document discovery runs. Reproduction of the two final
projections requires only the committed sources.

## Discovery

Working directories were `tw=work/traces`, `fw=work/forms`.
We used the cache driver described in the [forms experiments](../2026-12-28-forms/experiments.md),
always for exploration only. [edges.py](edges.py) gives the exact
formulas used in the final checks.

* `python3 -BS "$tw/span.py"` tried both orientations and both
  signs of the parameter indexing digit $m-1$ with $1\le m\le4$
  (sign selects orientation). For zero the adjacent digits were
  combined if their sum was at most 3. Initially the fine menu
  missed `11/11`, `133/23` and `1321/2312` even for one choice.
  Splitting the first entry helped. For the latter two pairs
  we needed a different source across roughly 4.19916 to 4.21318.
  The final proof never uses a zero digit.
* The new mid projection used the tri graph and `11/11` only,
  windows $[4+i/1000,4+(i+1)/1000]$, $199\le i<217$.
  `"$fw/load" "$fw/grid" $(cat "$tw/mid.args") < "$tw/mid.dat"`
  passed all 18 windows (4.32 user, .12 system seconds).
* `python3 -BS "$tw/multi.py" 4` required two positive separator
  digits in one orientation. The remaining cases of `12/23`,
  `121/23123` and `12133/23123` were confined to about 4.172911006
  through 4.17503297. The final local row replaces a slightly larger
  interval. `python3 -BS "$tw/small.py" 13` tested hulls from `11/11`.
  It detected a shortfall near 4.17483578 with five bans, none in
  that test for three of the following variants. Hull overlap alone
  was inconclusive.

For the local trials take `131,2313,3132` plus the word in the
first column and its reversal. Each trial started from `11/11`,
with $[4+i/10000,4+(i+1)/10000]$ and $i$ as below. Every projection
here and for mid used `(24,4,3,12,24)` as in
[the finite mesh](../2026-12-28-mesh/proof.md), inverse tolerance
$2\cdot10^{13}+1$, wide-first order. Per window the advance cap
was 1,350,000 locally and 1,300,000 for mid. The scratch invocation
for a new grid was of the form

```sh
(ulimit -t "$cap"; time "$fw/replay" --wide-first $(cat "$tw/$name.args") < "$tw/$name.dat" > "$tw/$name.raw" 2> "$tw/$name.log")
```

|extra word|inclusive $i$|CPU limit|user / system seconds|first stops in unsuccessful windows (approximate)|
|:--|:--|--:|--:|:--|
|12132|1728–1750|220|91.40 / .30|4.172821673127485, 4.173060799401889, 4.173101165318817, 4.173244277167507|
|21323|1729–1733|240|100.93 / .40|4.173060780213092, 4.173244381834994|
|213231|1729–1750|230|134.23 / .65|4.173060799355473, 4.173244381834994|
|1213231|1729–1750|277|179.17 / 1.21|4.173060799401952, 4.1732443818350955|

All four returned status 2. The first stop in the table lies outside
the eventual local range. These are limitations of the trials only.

## Resolving the three windows

We kept the `12132` variant and varied the fixed stems before
the usual suffix graph. A search `narrow.py` around the stops
with radius $10^{-10}$ and cutoff 400,000 nodes was partial.
Narrowing to a few $10^{-14}$ and subdividing the wider arm to
width sum $10^{-14}$ gave candidate stems. `scan.py`, `patch.py`
screened heights and the two separator tests. An initial ten-pair
menu (`a0`) used the scratch grid driver. It still stopped near
4.173060799453531, 4.173101279376763 and 4.173244380972543.
The numbers of advances per entry were
`415422 10 0 0 0 3 99 0 0 0`.

```sh
python3 -BS "$tw/direct.py" tri
python3 -BS "$tw/bridge.py" a1 a2 30
python3 -BS "$tw/driver.py" a2 a3 a2 40
```

The diagnostics above screened prefixes leaving an accepted
remaining suffix from the new end state. The first two windows
passed after more entries were added. Starting just after
stops in the third window helped to locate several narrow problems
near 4.17324438 and 4.17324452. The last diagnostic skipped across
nine short ranges. **No skip is used by the final verifier.**

An alternative considered matching unrelated CF continuants at
those heights. The initial prefix test `python3 -BS "$tw/pair.py"`
used continuant cutoff 490,000 and at most 200 prefix pairs per
target, without certifying a common denominator. We instead allowed
internal `131` occurrences and checked competitors directly.
`free.py` and `free2.py` used outward CF hulls, trials limited
to 5,000 nodes per point, pruning on competitor minima. Initial
fits allowing six extra digits were sometimes too coarse.
Testing up to 17 extra digits and the orders `123,213,321,312`
at up to 660 nodes located much shorter entries. For instance
`1111211112/113111121113` helped in the first six skipped ranges,
then `1111/113112` and `111121/11311113` sufficed for the third
window in combination with `11/11`. Applying the same idea at
the two earlier stops (590 nodes, up to 12 extra digits) produced
the other three entries. The resulting six-pair menu passed
$i=1730,1731,1732$ and then the whole local row in the scratch
driver (3.09 user, .10 system seconds for all 22).
The fresh output below agrees after omitting the table-progress
lines absent on a cache hit.

## Fresh replays

The complete commands from the repository root are

```sh
tr=research/2026-12-28-traces
python3 -BS "$tr/replay.py" --audit
python3 -BS "$tr/replay.py"
```

The second command selects `$CXX` if set. In the first production
pass we ran the identical C++ sources directly using the GCC
binary from [forms](../2026-12-28-forms/experiments.md).

```sh
(ulimit -t 166; time "$fw/replay" --wide-first $(cat "$tw/mid.args") < "$tw/mid.dat" > "$tw/fresh.raw" 2> "$tw/fresh.log")
(ulimit -t 159; time "$fw/replay" --wide-first $(cat "$tw/b3.args") < "$tw/b3.dat" > "$tw/new.raw" 2> "$tw/new.log")
```

Both succeeded. We compared both input streams byte for byte and
the arguments integer for integer with `replay.inputs`, then parsed
and audited both full outputs to create the records. The first
comparison for mid reported a difference from the scratch output
due to the missing progress lines. Removing only lines beginning
`level ` from the fresh output gives identical row data in both cases.

|row|GCC user / system seconds|windows|advances|raw SHA-256|
|:--|--:|--:|--:|:--|
|mid|79.46 / .29|18|872,360|`448243113950aa048d70a10cc119f902172126905a035f764919c00d66090d7b`|
|local|90.65 / .35|22|460,870|`30685909dd52a43f5103608d5e3c3d8e3240cc9e2952d93345f6454916bf10c0`|

For Clang the compiler wrapper `w=work/escape`, `"$w/clang-ubsan"`
invokes `clang++ -fsanitize=undefined -fno-sanitize-recover=all`.
A separate initial mid replay took 118.85 user, .46 system seconds,
with identical output. The joint run

```sh
(ulimit -t 220; time CXX="$w/clang-ubsan" python3 -BS "$tr/replay.py")
```

succeeded with both receipts including the checksums identical,
250.97 user, 1.19 system seconds including the compiler, Python
and both subprocesses. The per-process CPU cap applies separately.
After increasing the minimum seam slack from $1/50000$ to $1/28000$
the arithmetic audit passed with the same records. The C++ inputs,
projection and selected cases did not change.

The earlier results have separate full reproduction commands for
[all four earlier mesh rows](../2026-12-28-forms/README.md#replay),
[the transition with its rank cache](../2026-12-28-seventh/README.md)
and [the high span](../2026-12-20-width/span.md#11-禁止語の場合).
The audit here includes their relevant input, receipt or guard
comparisons. The rank argument and earlier finite chains are invoked
as prior results. Neither a new interval nor an infinite sequence
of progressively finer projections follows from the two replays.
The next question is whether one can produce arbitrarily fine
two-choice approximants in the still unresolved range below $E$.
