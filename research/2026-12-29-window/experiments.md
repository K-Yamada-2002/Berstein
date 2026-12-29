# Development of the centered test on pairs of cylinders

29 December 2026 UTC. Working base
`7cc4d21d98fc67d9bc76c3eaec28ca7e70615a50`
with the [restart experiment](../2026-12-29-restart/README.md)
in progress. Pinned upstream
`3d149dc34f94e67fee0bd2a9a51642a9ba8fd537`.
Separate single-process local diagnostics. The times below are
CPU user + system / limit in seconds. Compiler and ranks as in the
[earlier log](../2026-12-29-restart/experiments.md).
Local names refer to temporary tuning tools.
None of the samples here certify a cover. An intentional failure
at the end reports `diagnostic` or `diagnostic run only` with
status 1, including on samples with zero deferrals.

## Extra digits at a maximum

Start with all 18 pairs (ordinary source, word) in `post.py`.
After finding a maximal height using `guard.sharp`, read 34 digits
to its left followed by the digit 3 and 34 to the right. Compute
possible states from all 34 ordinary sources. Look for a forbidden
word of the old 11-rule system through the marked center, starting
at indices 24–34 (zero-based). Take the first such occurrence,
extend its right end by the specified number of digits and add it
as a ban at that source. These trial heights use rational
enclosures, without the exact radical evaluation of the final guard.

```sh
w=work/window
r=work/restart
u=work/run
d=research/2026-12-29-restart
g=research/2026-12-28-run
python3 -BS "$w/climb.py" 12 3
python3 -BS "$w/climb.py" 5 5 NEW j
python3 -BS "$w/climb.py" 22 2 NEW u
python3 -BS "$w/climb.py" 24 3 w12 p
python3 -BS "$w/climb.py" 7 5 p4 y
```

The first trial, .88+.04/4, was started with base
`4c27feb` and the running restart experiment. The other trials
took .83+.05/5, 1.46+.06/8, 1.41+.06/10 and .99+.05/6 respectively.
The number after a letter counts extra bans from that trial's
starting point. For example `p4` is four more after `w12`.

|Trial|Height, leading digits|
|:--|--:|
|initial|4.31157503880125|
|j2|4.31157496051760|
|w2|4.31157443498888|
|w12|4.31155925422945|
|p2|4.31155746253775|
|p4|4.31155376134726|
|y6|4.31155273947956|
|p8|4.31154775168116|
|p18|4.31153121990715|
|p24|4.31151760091747|
|u10|4.31154775168116|
|u22|4.31149827223499|

A floating point scan at five shape values in the starting
state 11 (.75+.06/4) checked sensitivity to the incoming fraction
in `2113121123121` near the minimum shape .27465947.
Rechecking `w12,p1,p2,p3,p4,p6,p8` with `sharp` (.91+.04/6)
gave respectively 1,2,1,1,1,1,1 maximizing edges.
An initial radical evaluation on `p8` passed strings instead of
integer tuples (.85+.05/6). On integer tuples (.79+.04/4)
the two terms were $(99-\sqrt{165})/146$ and
$11978/16601-2\sqrt{10}/83005$.
A reverse scan of ordinary sources (.01+.01 s at most, limit 4)
stopped at the first suffix implying the specified ending state.
For 8 the suffixes are `111213,21213,31213`, for 27
`211213,311213,2213,3213`, and for 11,13,22,30,31
respectively `1113,3113,2113,23,33`.
`python3 -BS "$w/checkcap.py" p8` (1.71+.05/10) compared 148
states against 295 literal states, 297 pairs and 708 transitions.

## Pilot commands and settings

`special.py` modified the local `extagree,extdelta` of the preceding
experiment to check the actual ordinary triggering state and the
union of the complete specified extra suffixes when testing for an
ignored alarm. `winagree,windelta` builds took 6.04+.42 and
6.25+.19/28. Use `-std=c++17 -Wall -Wextra -O3` throughout.

```sh
args=("$CACHE/chart" "$CACHE/rows" "$CACHE/bres" "$CACHE/lowres" \
      "$u"/bench/p{0,1,2,3,4,5,6} "$g/holes.txt" "$d/pending.txt")
env FROM=1 TO=2 SUBSET="$r/g4.first" MATRIX="$r/mR" LANGUAGE="$w/$name" \
    "$w/windelta" "${args[@]}" < "$u/p1"
```

Here `g4.first` is the prior list of 19 first failing boxes.
Settings N0 and O1 are from `mR` of the preceding experiment.

|Trial|N0 passed|O1 passed|CPU and limit|
|:--|--:|--:|:--|
|w2|17|19|12.20+.78/44|
|w12|17|19|12.44+.68/61|
|j2|16|18|13.11+.66/61|
|u10|15|18|13.54+.84/61|
|u22|12|15|17.53+.89/61|

For whole flag tests the command template is the following.
The environment variables in `settings` are listed below.
The prefix `PICK` is optional. When used it selects the jobs
to test **after** declaring the entire subset open. All other
jobs outside the subset are assumed resolved for a pilot.
The output at `log` below means both redirects in the command.

```sh
env FROM="$first" TO="$((first+1))" SUBSET="$subset" LANGUAGE="$w/$name" \
    "${settings[@]}" "$w/$program" "${args[@]}" < "$u/p1" > "$log" 2> "$log.log"
awk '$1=="defer"{print $3,$4}' "$log.log" > "$next"
```

The coarse and fine meshes are 16 and 32 for `first=0,1`.
U,V are the settings from `e3,e4` of the preceding experiment.
O is O1 on a whole test. Exact lists in command order follow.

```text
U TIGHT=1 CAP=96000 MAX=2000 SUB=9 DEG=21 MID=16 TURNS=2 BACK=11 FIRST=0 EARLY=46000 RETRY=12000 DELAY=1 TRIM=840 SOON=1 PRIO=5 STRIDE=5 SECOND=13500 DIR=0 REV=1 SHORT=13000 TOTAL=960000 BOX=5200 WIDE=10 ALT=0 PRE=1 HIST=11
V TIGHT=1 CAP=375000 MAX=5000 SUB=16 DEG=27 MID=18 TURNS=3 BACK=16 FIRST=0 EARLY=93000 RETRY=34000 DELAY=1 TRIM=920 SOON=1 PRIO=4 STRIDE=5 SECOND=24000 DIR=0 REV=0 SHORT=16000 TOTAL=5540000 BOX=13100 WIDE=11 ALT=0 PRE=1 HIST=11
O TIGHT=1 CAP=880000 MAX=11000 SUB=17 DEG=27 MID=18 TURNS=2 BACK=18 FIRST=0 EARLY=200000 RETRY=46000 DELAY=1 TRIM=1900 SOON=1 PRIO=4 STRIDE=5 SECOND=60000 DIR=2 REV=0 SHORT=16000 TOTAL=17900000 BOX=41000 WIDE=10 ALT=0 PRE=1 HIST=11
P TIGHT=1 CAP=1370000 MAX=17700 SUB=21 DEG=27 MID=17 TURNS=3 BACK=20 FIRST=0 EARLY=123000 RETRY=76000 DELAY=2 TRIM=1500 SOON=1 PRIO=4 STRIDE=4 SECOND=41000 DIR=0 REV=1 SHORT=18000 TOTAL=27200000 BOX=55000 WIDE=11 ALT=0 PRE=1 HIST=11
```

`winagree` on `w2` and subset `$r/h5`, U, left 106/287
(94.51+1.64/196). V on these 106 left 24 (98.06+2.10/242),
all via row 389184 or 416672. Call this last set `w2.5.in`.
On `w12`, with the same 24 open, select (524,0),(2131,0),(2892,0).
O deferred all three (32.91+1.01/108).
P deferred 524 and 2131, then reached the CPU limit on 2892
(112.03+1.44/113). This last case remained unknown.
`targets.py ../window/w12.5 ../window/w2.4` extracted the
stuck boxes as in the earlier log. Across the three boxes of
`w12.5.requests`, `windelta` with `TRACE=1` on settings
O1,O0,P1 passed 0,0,3 (16.18+.63/68). O0 is the old `mS`.
P1 is P5 in the next table with 1,000,000 and 17,000 as its
first two parameters.

## Tests in narrower coordinates

The local `fresh.py` duplicated `Query::visit` to refine arbitrary
shape endpoints after a group test. The first build script failed
to match the statistics line (.02+.01/29), then generation took
.01+.01 and compilation 6.08+.34/29. On `w12` with the same 24
open and the same three selected, P with `REFINE=4 EXTRA=8` reached
the 125 s CPU limit (124.25+1.21) before a result. Status unknown.
With only (524,0) selected, `REFINE=8 EXTRA=8` and P except
`TOTAL=6840000 BOX=18500`, it deferred after 7,285,057 visits
(110,899 of 121,659 fine reuse tests, 40.19+1.16/75).
This approach was not used below.

`tangent.py` (.02+.01, build 5.94+.34/29) added the
[centered cover](center.hpp) to `winagree`. `tandelta.py`
(.02+.01, build 6.35+.35/29) did the same for the individual boxes.
Use the midpoint of each actual ordinary continuation interval
in the fractional coordinate. `POINT` is a visit budget per focus,
`START` a minimum length of the opposite word, `LEFT` a number
of attempts per focus and `STEP` a period in the splitting level.
A failed attempt still leaves the ordinary enclosure to process.
In the full job template use `program=tangent`. The settings are

```text
A TIGHT=1 CAP=96000 MAX=2000 SUB=9 DEG=21 MID=16 TURNS=2 BACK=11 FIRST=0 EARLY=46000 RETRY=12000 DELAY=1 TRIM=840 SOON=1 PRIO=5 STRIDE=5 SECOND=13500 DIR=0 REV=1 SHORT=13000 TOTAL=960000 BOX=5200 WIDE=10 ALT=0 PRE=1 HIST=11 POINT=5500 START=6 LEFT=5 STEP=3
B TIGHT=1 CAP=480000 MAX=5000 SUB=16 DEG=27 MID=18 TURNS=2 BACK=16 FIRST=0 EARLY=93000 RETRY=34000 DELAY=1 TRIM=920 SOON=1 PRIO=4 STRIDE=5 SECOND=24000 DIR=0 REV=1 SHORT=16000 TOTAL=5540000 BOX=13100 WIDE=11 ALT=0 PRE=1 HIST=11 POINT=13000 START=6 LEFT=5 STEP=3
C TIGHT=1 CAP=1370000 MAX=17700 SUB=21 DEG=27 MID=17 TURNS=3 BACK=20 FIRST=0 EARLY=123000 RETRY=76000 DELAY=2 TRIM=1500 SOON=1 PRIO=4 STRIDE=4 SECOND=41000 DIR=0 REV=1 SHORT=18000 TOTAL=15600000 BOX=55000 WIDE=11 ALT=0 PRE=1 HIST=11 POINT=16000 START=5 LEFT=7 STEP=3
D TIGHT=1 CAP=1780000 MAX=22200 SUB=26 DEG=29 MID=21 TURNS=4 BACK=21 FIRST=0 EARLY=206000 RETRY=124000 DELAY=2 TRIM=2100 SOON=1 PRIO=4 STRIDE=6 SECOND=68000 DIR=2 REV=0 SHORT=21000 TOTAL=12200000 BOX=42500 WIDE=11 ALT=0 PRE=1 HIST=13 POINT=16000 START=5 LEFT=7 STEP=3
```

The same (524,0) passed with the short version of P just described
and `POINT=13000 START=6 LEFT=5 STEP=3` (14.85+.72/65).
C passed both (2131,0),(2892,0) with the 24 open (30.39+.84/99).

For `tandelta` use the `windelta` template above with
`POINT=16000 START=5 LEFT=7 STEP=3`. The rows for matrix `mT`
are O1,O0,P1 and `mP` is P1 alone. A visit to `setup(1)` in
these tests already enables tightening. On the original 19 first
boxes, `u22` passed 15 with each of the three rows of `mT`,
deferring (359,1),(765,1),(1646,0),(2030,0) (20.13+.88/82).
On `p2,p8,p18`, `mP` passed 19,19,18 (2030 deferred) for
10.38+.67, 10.56+.56 and 11.66+.60/42.

For `p8`, start on the whole of `h5` and use `first=0` for A,
`first=1` subsequently, keeping the deferred tests as the next
open subset.

|Settings|Open before|Deferred|CPU and limit|
|:--|--:|--:|:--|
|A|287|118|89.58+1.45/268|
|B|118|17|215.64+2.46/342|
|C|17|6|60.41+1.14/389|
|D|6|6|19.63+.57/142|

The six (`p8.6.in`) are lines 765,766,2244,2245,3591,3592 all
with variant 1 via row 1133776 at rank 5. The following
commands selected two boxes after each of the last two passes.

```sh
python3 -BS "$r/targets.py" ../window/p8.5 ../window/p8.6
head -2 "$w/p8.5.requests" > "$w/r5.requests"
head -2 "$w/p8.6.requests" > "$w/r6.requests"
```

Use `TRACE=1` in the `tandelta` template. These are the four
rows of `mQ` then `mR` in the [previous column order](../2026-12-29-restart/experiments.md).
`mS` here consists of the first two rows of `mQ`.

```text
P5 1370000 17700 21 27 17 3 20 0 123000 76000 2 1500 1 4 4 41000 0 1 0 11 1 11 0
Q1 1780000 22200 26 29 21 4 21 0 206000 124000 2 2100 1 4 6 68000 2 0 0 11 1 13 0
Q2 1780000 24200 25 32 14 5 17 0 154000 164000 2 2300 1 6 5 57000 1 1 1 12 1 14 0
Q3 1820000 21000 29 27 19 4 19 0 127000 65000 1 1150 1 3 7 36000 0 0 0 12 1 11 0
R0 1920000 16000 23 27 21 2 16 0 13000 13500 1 445 1 5 7 6000 0 0 0 11 1 11 0
R1 1920000 27000 27 30 21 4 20 0 21000 30000 1 900 1 4 8 10000 1 0 0 12 1 11 0
R2 1860000 25000 24 30 18 2 16 0 35000 54000 1 500 1 3 5 17500 0 1 1 11 1 12 0
R3 1950000 26000 26 31 20 4 18 0 0 0 1 850 1 5 0 0 0 0 0 12 1 11 0
```

On `p8` and `r5`, `mQ` passed 0,1,1,1 (766) in 17.13+.60/57.
With `POINT=28500 START=5 LEFT=9 STEP=2`, `mR` passed 766
only (12.05+.47/57). The `r6` boxes are the same target with
two alerts. Both rows of `mS` passed both boxes for `w12,p2,p4`
(10.41+.47, 10.81+.43, 10.82+.45/44), neither for `p5,p6`
(15.91+.52, 16.59+.62/44). Restricting the ban after the
old ninth rule at 8 to allow the continuation `1221` suggested
`y6`. On all six jobs `y6` deferred three under C (24.72+.57/111)
and none of the three under D (13.89+.63/89).

## Choosing the suffixes

Combined `y6` with each of `p8,p18,p24` minus `p5`, getting
`z0,z1,z2`. All gave height 4.31155236042604834 to the shown
digits (1.01+.06/5). In `python3 -BS "$w/shortset.py"`
(.93+.03/5), repeatedly remove words with a shorter banned
prefix at that source, and merge three final digits on siblings
of length at least 11. Let $T$ be `21131211221221` from 8.

|Set|Before simplification|Bans|States|Edges|Leading digits|
|:--|:--|--:|--:|--:|--:|
|c0|p4|26|141|346|4.31155376134726|
|c1|y6|28|142|347|4.31155273947956|
|c2|y6 with p6 minus p5|29|143|349|4.31155236042604|
|c3|z0|31|146|357|4.31155236042604|
|c4|z0 with T1|32|147|359|4.31155180985126|
|c5|z0 with T1 and T2|33|147|358|4.31155153520298|

C on `p8.6.in` deferred all six for c5 and three for c2
(23.29+.71, 23.49+.61/111). D on the remaining c2 jobs passed
the three (12.35+.55/102). This is how we chose c2. No result
from the assumed other jobs is used in the proof.

`python3 -BS "$w/checkcap.py" c2` (1.39+.03/6) and evaluation
of `guard` with exact `arm` on both tails (1.00+.02/6) gave the
literal graph comparison and the two radical terms. The first
`postwindow.py` run expected 45 literal words (1.53+.03/7).
Recounting gave 46. After correcting that assertion it passed
(2.28+.03/7). The extra words are obtained by prepending the
shortest synchronizing suffixes to each new ban. The paired
graph check is required even with this construction.

## Complete run at c2

Started with the above working base and finished after
`7c2047416fd4dc6be6ecafc768bd53571e34820b`. The initial
generation was while the first restart cross-check still used
the previous spelling of `specialization()`. The temporary
`trial.py` bound the `post` import during that single call
to `postwindow`, restoring it in a `finally` clause.
The first-generation source and the final ordinary source were
compared **byte for byte**. All paths below are from the root,
using the previous local rank cache. Use the same compiler
wrapper as in the [restart record](../2026-12-29-restart/experiments.md#complete-replay).

```sh
w=work/window
u=work/run
d=research/2026-12-29-restart
g=research/2026-12-28-run
j=research/2026-12-29-window
CACHE=/private/tmp/berstein-lift-1225
mkdir -p "$w/full"
(ulimit -t 29; python3 -BS "$w/trial.py" "$w/full" &&
 work/escape/cxx -std=c++17 -O3 -Wall -Wextra \
 "$w/full/window.cpp" -o "$w/full/window")
args=("$CACHE/chart" "$CACHE/rows" "$CACHE/bres" "$CACHE/lowres" \
      "$u"/bench/p{0,1,2,3,4,5,6} "$g/holes.txt" "$d/pending.txt")
(ulimit -t 2780; "$w/full/window" "${args[@]}" < "$u/p1" \
    > "$w/full/first.json" 2> "$w/full/first.log")
shasum -a256 "$w/full/"{window.cpp,first.json}
```

The equivalent generation with the present files uses
`python3 -BS "$j/build_window.py" "$w/full"`. Generation .53+.03,
build 5.94+.32 s. The linker again warned about the deployment
target of the local C++ library. Complete run 06:07:47–06:30:06
UTC, 1289.91+12.42/2780 s, elapsed 22:02.44, exit 0.
The generated file and raw output had these SHA-256 values.

```text
4ebe5274ef50ec2c4c651e6ff9c7c2a2708e35bf7db1c438a09f9dfe0c4f2c22
7037fafb0bf3dd4fd2f0a546ac552e3e2d7450ff9c7ff93a3884986d23c3a26f
```

|Pass|Input|Deferred|Child CPU at end|
|--:|--:|--:|--:|
|0|18,028|12,899|56.8863|
|1|12,899|2,063|432.375|
|2|2,063|606|804.23|
|3|606|243|1037.74|
|4|243|7|1275.96|
|5|7|6|1296.97|
|6|6|0|1302.1|

At pass 1 there were 1,519 common deferrals with the restart
experiment, 279 old-only and 544 new-only. At pass 4 there
were lines 765,766,2244,2245,3591,3592 with **variant 5**
and (2892,0). Pass 5 deferred just the six with variant 5,
again at row 1133776, cell 53, with the lower height
$53+5/1024$ in cell units. All six passed on the last round.
Of 1,050,444 centered tests on specified subcylinders,
887,069 gave coverage. A single test need not solve the
entire alarm. The largest rewind on either arm was 21.

## Independent source and input checks

Working base `7c2047416fd4dc6be6ecafc768bd53571e34820b`.
`python3 -BS "$j/window.py" --help` took .11+.03/8 s.
After updating the restart generator to accept the optional
module and changing the cross-build counter to C++17, ran

```sh
mkdir -p "$w/audit3"
(ulimit -t 12; python3 -BS "$j/build_window.py" "$w/audit3" &&
 cmp "$w/full/window.cpp" "$w/audit3/window.cpp" &&
 python3 -BS "$j/build_window.py" "$w/audit3" --cross)
(ulimit -t 22; clang++ -std=c++17 -Werror=c++20-extensions \
 -fsyntax-only "$w/audit3/window.cpp")
```

Generation .51+.02 and .50+.02, syntax .60+.04 s. The ordinary
file was unchanged. The new cross-build SHA-256 was
`c010a82b521cc9c2c7fd2bbd7108dd552336dfa694b76b85fd62a5b594e221b9`.

The saved earlier trial, both directions of the alarm checks
and the complete 11-rule partial replay are the same as in
[the immediately preceding verification](../2026-12-29-restart/experiments.md#complete-replay).
No result specific to the more relaxed guard there is assumed.
Reconstructed the first receipt from the ordinary child output
and checked every manual input (6.02+.11/39 s). The local
names in these commands identify the files above. The
[normal replay](window.py) regenerates the inputs in a temporary
directory. The old alarm, cut and pending SHA-256 values were

```text
587950b23f475a37490331863f15b54149a739a24dfa4e1d347ee9717db44d21
0f82ddf68451104ecc3f964cf5a688140ee465e17a68eecfc36c4312be632a47
c2d1c062a141f22847240b2f5d0767cc6e3e5bc9dc7741620f9ed3f6cae56d85
```

```sh
python3 -BS - "$j" "$CACHE" "$u" "$g" "$d" "$w" <<'PY'
from pathlib import Path
import json,sys
d,cache,run,sources,restart,scratch = map(Path,sys.argv[1:])
sys.path.insert(0,str(d.resolve()))
import window as w
old=w.restart.old
prior=w.inputs()
assert list(old.d.plan.PINS)==["chart","rows","bres","lowres"]
for name,digest in old.d.plan.PINS.items():
    assert old.d.plan.filehash(cache/name)==digest
assert old.d.plan.filehash(run/"p1")==prior["trial"]["plan"]["sha256"]
headers=list(old.n.headers())
assert len(headers)==7 and old.history()==prior["histories"]
assert all((run/"bench"/f"p{i}").read_bytes()==b for i,b in enumerate(headers))
assert old.CUTS.resolve()==(sources/"holes.txt").resolve()
assert w.restart.PENDING.resolve()==(restart/"pending.txt").resolve()
record=w.receipt(json.loads((scratch/"full"/"first.json").read_text()))
assert record["checker_sha256"][0]==old.d.plan.filehash(scratch/"full"/"window.cpp")
(scratch/"full"/"receipt.json").write_text(json.dumps(record,indent=2)+"\n")
PY
```

## Full cross-check with undefined-behavior detection

```sh
set -eo pipefail
(ulimit -t 5580; CXX=clang++ python3 -BS "$j/window.py" \
 --cached-ranks "$CACHE" --cross --sanitize \
 > "$w/verify.json" 2> "$w/verify.log")
cmp "$w/full/receipt.json" "$w/verify.json"
python3 -BS - "$w/full/first.log" "$w/verify.log" <<'PY'
import sys
one,two=([line.split()[1:5] for line in open(f)
          if line.startswith("defer ")] for f in sys.argv[1:])
assert one==two and len(one)==15824
PY
cmp "$w/verify.json" "$j/verification.json"
(ulimit -t 22; python3 -BS "$j/window.py" --audit)
python3 scripts/check_upstream.py
python3 -m unittest discover -s tests -v
python3 scripts/render_intervals.py --check
```

The cross run started at 06:31:47 UTC on the working tree
from `7c2047416fd4dc6be6ecafc768bd53571e34820b` and finished
at about 07:15:02 UTC, 2560.60+17.32/5580 s, elapsed 43:15.23.
Exit 0. Its sources were held fixed. The unrelated changes
through `cc464af683090c17b986caa100a1ce412f16be89` include
the common restart code in the form used here.

The ends of passes 0–6 were at 138.771, 941.132, 1608.48,
2044.48, 2484.3, 2520.49 and 2529.27 child CPU seconds.
The additional second-visit tests reported 169,217,131 visits,
370,253,924 comparisons, 1,727,512 hits and 810,981 matching
whole cuts. The older cross counters were 168261, 71046040,
16578, 6176598. Both paths shared the main coverage algorithm.
The extra checks on the cross path concerned the endpoint
sweep and the separate treatment of reusing certified rows.

The raw counts, every ordered deferral (pass, line, variant,
visit count), and the whole reconstructed receipt agreed.
Saved SHA-256
`9496f4754bca6536d746be725ff43a40096bc55dc9a87e19a6041ab6be70de4b`.
The lightweight audit passed in 5.23+.04/22 s.
The pinned upstream check, all 64 tests and rendering check passed
in .02+.02, 6.02+.43, .02+.01 s, each with a limit of 69 s.
No registry or figure change.
