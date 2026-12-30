# Reservations and additional restrictions

29 December 2026 UTC. First diagnostics at
`baf19fd6b990ead995cc3e676af465aa61022e00` with the working changes
later recorded as `c55857b54470ed6a337e40c98987b77c62269867`.
Subsequent tests use the latter commit, still with upstream
`3d149dc34f94e67fee0bd2a9a51642a9ba8fd537`. Local CPU seconds
user + system / limit, single process per table test. Scratch files
are under `work`. All trial indices below start at zero.

## Changing one or more pasts

The following are **pilots**. They assume all responses outside
the input list have been resolved. Changing any cut without
rechecking what was used to reach the affected cells may leave
incorrect assumptions. None of these results is used as proof.

Start with the 184 pending pairs (line number from 1, variant)
after the [six complete passes](../2026-12-29-trim/prefix.json).
The 16 first unsuccessful parent rows suggested changing the
corresponding arrival cells. Collect the `stuck` output when present.
For the subdivisions of parent cell $z$, divide the height
endpoints by $2^{30}$ and round outwards to obtain ticks of
$1/1024$. First grouping .05+.01/4. For instance, arrivals at
row 1372591 with tag 2 occurred at 472–486 in cell 173 just
before the existing 517–558 cut. The 21 jobs with first parent
288640 all had tag 2 at the end of cell 139. Checking for
matching entries in the 11-rule alarm file by `awk` took
1.81+.08/4. A separate diagnostic of the heights evaluated
each 3 of rules 5,6,9–11 with both endpoints of the past shape
and both endpoints of the ordinary future, .09+.04/6. For rule
9 starting at 8 the four corner heights at its fourth digit
ranged from about 4.311357 to 4.311577.

Use `x=work/trim`, `ix=$x/check`,
[the GNU 14 wrapper, CACHE and u](../2026-12-29-trim/experiments.md).
The temporary `mixbuild.py` made the following changes to
`ix/trim.cpp`. Allow the counters to increase. After loading
the initial tests, keep only `SUBSET` and require its size.
Set `first,last` from `FROM,TO`. Keep all unselected jobs
outside `PICK` open at every stage. Print successful jobs and
per-job timings as well. A second variant `withcaps` prints
the same information as `stuck` when the search stops on the
box or visit limit instead. These changes concern ordering,
scope and logs only. All outputs with unresolved cases are
expected to exit 1.

```sh
python3 -BS "$x/mixbuild.py"
"$CXX" -std=c++17 -O3 -Wall -Wextra "$x/mix.cpp" -o "$x/mixer"
python3 -BS "$x/mixbuild.py" withcaps
"$CXX" -std=c++17 -O3 -Wall -Wextra "$x/withcaps.cpp" -o "$x/withcaps"
```

First .02+.01/8, 6.47+.38/23, second .02+.01/5,
5.97+.32/23. Same linker warning as before.

For each pilot, apply the listed edits to the [5,772 cuts](../2026-12-29-trim/cuts.py).
An edit has the six fields `row cell side tag lower upper` encoded
in [the trial changes](trials.txt). A tag is $-1$ for a global
cut or the sum of the route base and prefix length. The bases in
order are 0,13,28,43,57,71,85. Add the corresponding
`(row,cell,side,tag,-2)` to the end of `ix/pending` unless already
present. The list `all` is the old 184 plus one test (variant 0)
per changed record, with duplicates removed. Rerun the entire
list when changing edits. Grouping the subsequent `stuck` lines
cost at most .05+.02/5 per pass. A count of all such cells in
the first four pilots and the original scan took .07+.01/6.

```sh
python3 -BS "$x/mix.py" "$name"
k="$x/$name"
prh=("$CACHE/chart" "$CACHE/rows" "$CACHE/bres" "$CACHE/lowres" \
     "$ix"/p{0,1,2,3,4,5,6} "$k/holes")
env FROM="$first" TO="$last" SUBSET="$k/$list" PICK="$k/$pick" \
    "$x/$program" "${prh[@]}" "$k/pending" < "$u/p1" \
    > "$k/$out.raw" 2> "$k/$out.log"
```

For `mix` first pick all changed records plus the first test for
each (first parent, tag) of the old 184. Use a separate tag when
there is no `stuck` line. This is `narrow` with 39 tests. Pass 2
verified 14, leaving `q1` of size 189 including untouched jobs.
In every other run pick the entire named input list.

|Pilot|Edits|Cuts|Prepare|Binary|Passes|Input and remaining counts|CPU|
|:--|--:|--:|:--|:--|:--|:--|:--|
|mix|19|5786|.06+.02/8|mixer|2 narrow|203,189|17.52+.91/29|
|mix q2|19|same|same|mixer|2–4|189,109,107,104|230.56+1.88/570|
|mix2|33|5798|.06+.02/5|mixer|2–3|217,93,92|74.01+.94/180|
|mix3|46|5806|.06+.01/5|mixer|2–4|230,57,52,39|160.30+1.55/387|
|mix4|50|5810|.06+.01/4|withcaps|2–4|234,54,49,37|211.41+1.67/325|
|mix5|57|5816|.06+.02/4|withcaps|2–4|241,37,31,26|185.70+1.59/333|
|mix6|62|5821|.07+.01/4|withcaps|2–4|246,42,35,25|187.77+1.60/322|
|mix7|66|5825|.06+.01/4|withcaps|2–4|250,42,30,14|193.89+1.68/277|
|mix8|68|5827|.06+.01/4|withcaps|2–4|252,42,30,23|209.17+1.73/280|
|mix9|70|5829|.06+.01/4|withcaps|2–4|254,41,29,11|178.35+1.30/332|
|mix9 next|70|same|same|withcaps|5–6|11,0|32.05+.79/364|

The second list in `mix9` used `awk` on all pairs with no `proved`
line in the first log. Ended at pass 5 with none left.
Capturing the changes across trials up through versions 5, 6 and 9
in [trials.txt](trials.txt) took .02+.01/4, .01+.00/4 and .01+.00/4.
The last pilot still assumes the responses outside the sample.

## Protecting cells before the scan

Let `out=work/reserved`. First use 38 edited cells to generate
the [reserved scan](reserve.py) .09+.03/6 and run
`clang++ -std=c++17 -Wall -Wextra -fsyntax-only` .58+.21/16.
Counting original rescues from `c.raw` in the last three
passes took .03+.01/4 (3,497 / 11,433 / 3,291 expanded tests).

The local diagnostic `python3 -BS "$out/area.py" "$x" "$path" "$CACHE" "$k"`
started with the edited cells in version $k$. Also read the old `s.log`,
`mix/q2.log` and `mix2/trial.log` up through `mix$k/trial.log`.
For each `defer` in pass 2 or later with a `stuck` or `budget` box,
used the parent row in `uncovered` and the cells from the floor of
the lower bound through one before the ceiling of the upper bound
in units of $2^{40}$. Extend by one bin in either direction within
each row group, two bins for edited cells. Intersect with the
occupied ordinary cells.

|Through|Edited cells|With boxes|Expanded|Occupied|CPU|
|--:|--:|--:|--:|--:|--:|
|4|42|79|292|203|.24+.04/6|
|6|54|90|347|240|.23+.02/6|
|9|62|98|387|266|.25+.02/6|

Version 6 was sampled while testing, after fixing blank line
handling (.06+.01/6). Removed rows 583737–583739 at cell 68
(.01+.01/5), none edited. No additional reservation touches state
16. The first 263 cells of the experiment are explicit inputs to
the verifier. The method for choosing them is not a hypothesis.

Tried `extend.py` against the old pending list and `mix6`, `mix9`
(.59+.04/5, .60+.03/5). Matched by `cmp`. Generated `reserve.py`
output .09+.02/7 and verified hashes, comparison of the forward
program, and each `reserve::` insertion. Tested the previous receipt
and generation functions .15+.05/6. After choosing fields 2 and 5
of `end pass`, ran `verify.stages` on the first six passes of
the old supplement, `restart.audit_input` and `ordinary.sources`
(2.40+.05/8). Recovered the 16,257 ordered deferrals. Cross
generation with that pending list .62+.03/8, Clang syntax check
.88+.28/14.

## Full ordinary scan with 263 cells

To reproduce this exploratory version, in a separate copy remove
the final two lines of `edits.txt` and rows 1345435 and 1345854
from `cells.txt`. In `ordinary.py` replace the count 265 by 263
and use the digests from `scan-263.json` for the reserved list
and ordinary source. The forward checker did not change.
The current inputs directly reproduce the later version.

Use the same `CACHE` and compiler as in
[the previous scan](../2026-12-29-trim/experiments.md).
Here `w/cxx` is the local GNU 14 wrapper with
`SDKROOT=/Library/Developer/CommandLineTools/SDKs/MacOSX13.3.sdk`,
`-isysroot "$SDKROOT" -mmacosx-version-min=13.0`. Use the seven
previous headers, original alarms and the 5,772 restrictions
before the 70 further edits.

```sh
bag=research/2026-12-29-reserved
bw=work/reserved
delw=work/trim
wu=work/run
w=work/escape
t=$CACHE
mkdir -p "$bw"
ix="$delw/check";prh=("$t/chart" "$t/rows" "$t/bres" "$t/lowres" "$ix"/p{0,1,2,3,4,5,6} "$ix/holes")
(ulimit -t 10;time python3 -BS "$bag/reserve.py" "$bw") &&
(ulimit -t 25;time "$w/cxx" -std=c++17 -O3 -Wall -Wextra "$bw/reserved.cpp" -o "$bw/reserved") &&
(ulimit -t 6880;time "$bw/reserved" "${prh[@]}" < "$wu/p1" > "$bw/c.raw" 2> "$bw/c.log")
ret=$?;echo status=$ret;tail -4 "$bw/c.log";rg 'pending.* t |^cross |^reserved ' "$bw/c.log"|tail -11
```

Ordinary generation .09+.03/10, build 3.83+.28/25 with the
same SDK warning, scan 5048.26+48.48/6880. Expected status 1,
`unresolved atoms`. Of 2,512,758 flags the first part deferred
21,916. Together with the original restrictions, 13,678 cells
needed additional checks. The progress times are at **entry**
to each pass, while the last column below comes from the
finished pass.

|Resolution|Depth|Cutoff|Local|Entry seconds|Unresolved cells after|
|--:|--:|--:|--:|--:|--:|
|16|8|6|0|1690.82|10,272|
|16|12|6|0|1730.96|9,756|
|16|12|5|0|1845.44|8,528|
|16|12|5|1|2069.08|3,936|
|16|12|4|0|2520.57|3,527|
|32|14|4|1|2728.54|1,969|
|64|16|4|1|3809.52|1,686|

The final checks printed `cross 3781471 772064919 43864555 684559232`
and `reserved 263 17224403 4507`. The compact
[scan record](scan-263.json) including the changes from the older
pending list has SHA-256
`3653bb90b8409f6f2052d671eff174746ac59d1af74960b171ccfa67ca9ca177`.

## Checking all earlier and changed obligations

Started from `61ce2fe527af901b98ab42e375b3ee9eb2d1b012` with
the same working changes. Materialize the [first 70 edits](edits.txt)
on the whole table and add all their obligations to the 4,277
pending lines from the scan.

```sh
ix="$delw/check"
(ulimit -t 10;time python3 -BS "$bag/ordinary.py" "$bw" "$ix/holes" > "$bw/scan.json") &&
(ulimit -t 7;time python3 -BS "$bag/extend.py" "$bw" "$bag/edits.txt" "$bw/pending") &&
(ulimit -t 25;time "$w/cxx" -std=c++17 -O3 -Wall -Wextra "$bw/cover.cpp" -o "$bw/cover") &&
(ulimit -t 3990;time "$bw/cover" "$t/chart" "$t/rows" "$t/bres" "$t/lowres" "$ix"/p{0,1,2,3,4,5,6} "$bw/selected" "$bw/combined" < "$wu/p1" > "$bw/s.raw" 2> "$bw/s.log")
ret=$?;echo status=$ret;rg '^end pass' "$bw/s.log";tail -3 "$bw/s.log";tail -c 430 "$bw/s.raw"
```

`ordinary.py` .19+.04/10, `extend.py` .55+.02/7.
The selected table has 5,829 restrictions from 57 new and 13
enlarged entries. Eight of the 70 were already on the pending
list. This gives 4,339 lines, 1,742 cells and 18,937 tests after
expansion. Combined input SHA-256
`4a9ea9d3dd0f5f44250cfc80bccdf4262c3a00f95c33189d75e3bb49d63b18bb`,
generated checker
`ab814b181597c230a0c691b040a73635be6a57baa31bc2ecfe03403ebdd5346b`.

GNU build 5.87+.37/25 with the earlier linker warning,
supplement 2445.38+18.85/3990.

|Pass|Tested|Remaining|End seconds|
|--:|--:|--:|--:|
|0|18,937|13,462|64.36|
|1|13,462|1,979|512.51|
|2|1,979|583|945.22|
|3|583|217|1250.65|
|4|217|90|1750.13|
|5|90|40|2300.20|
|6|40|13|2432.82|
|7|13|13|2463.98|

**Not closed.** Exit 1, `unresolved restarts`. Of the 16,397 ordered
deferrals the last 13 are variant 1 of lines 556, 587, 634, 675,
1036, 1053, 2162, 2235, 2455, 2981, 3078, 4056 and variant 0 of
line 4285. The raw output SHA-256 is
`2918c774613734586896d6e731853b01b988d6a7de89d156ee2f8e0062c6be50`
and the trace digest is
`bdda9b80c46b72a817bb5d67313bd41be9f30892e8314aa6858cf2bd784ee8a5`.

## Two more forced predecessor states

The earlier trial did not see the full interaction. In pass 5
the `stuck` ranges included 17 at parent 1391926 and tag 85,
13 at 1345854 and tag 2, one at 460379, nine without a box
(.05+.01/4). By the last pass **all** failures first stopped at
1345854 in cell 154, tag 2. Their reported ranges were between
ticks 821 and 830. Comparing the initial pending lists and
pass numbers while pass 6 was running took .06+.01/4. Several
of these tests were absent in the earlier pending list, while
others had stopped at 1348787 instead. The ordinary state 9
has only the edge 1 to 10, and 10 only the edge 3 to 13.

For two pilots, add to the first 70 edits the following lines,
either the first alone (`alt1`) or both (`alt2`).

```text
1345854 154 0 2 755 859
1345435 154 0 2 755 859
```

The disposable `python3 -BS "$bw/change.py" alt1` and corresponding
`alt2` (.04+.01/4 each) copied `selected` and `combined`, changed
the two actual endpoints as specified using tag 2 for path 0 at
length 2, appended each `i 154 0 2 -2` obligation to the list
and added its index at variant 0 to the 13 failures. Use the
`withcaps` trial as before, `PICK=SUBSET` this whole list,
`FROM=2 TO=7`, each with a CPU limit of 140 seconds.

* `alt1` took 68.74+.90. From 14 it left 12 at each pass 2–6,
  now with first failing row 1345435. Exit 1.
* `alt2` took 8.70+.40. From 15 it left zero on pass 2, exit 0.
  This only tests the designated subset. Neither new row was
  reserved in the first ordinary scan.

Added those two rows at cell 154 to the reservations and verified
the source diff contained just those two insertions (.09+.04/7).
Retained all previous cells. Regenerated the earlier two sources
by filtering out the new reservations. Checked against the
previous build, recovered the earlier pending list, changes,
trace and failures, compared the `alt2` data with generation
at 72 edits on the earlier pending list, and checked
`ordinary.sources` with the new reservations (.21+.04/9).
For comparison only, those old pending obligations and two additions
give 4,341 lines, 1,744 cells, 18,939 tests. The selected restrictions
now have digest
`76680000757d79951204a68f95c678b74d7e861c12d645e4d0f334d7440db574`.

## Full ordinary scan with 265 cells

Started anew from `b61b519c83364796d9561f184007d7bcaaa939de`
with the updated working changes, same upstream. Repeated the
ordinary command above with `bw=work/reserved/paired`, making
that directory first. Used [all 265 cells](cells.txt).
Generation .09+.02/10. The new ordinary checker SHA-256 is
`4c79d0a40c0a3cd094e3e4abeda3536e806b9ed4cef653b72538e9511440ad39`.

While this was running, compared the two logs through entry
to the last pass. 1,972 cells vs 1,969. The three new cells
had the following five surviving alarms in the preceding pass.

```
350464 5 1 2 5
350464 5 1 2 8
606037 105 0 0 5
606037 105 0 0 8
1345855 154 0 0 -1
```

Using `withcaps` as above, `FROM=2 TO=8`, limit 50, `alt2`
restrictions, `PICK=SUBSET` all seven variants of the first
four and variant zero of the fifth. Sending only these five
lines as `pending` stopped at the diagnostic minimum count
(9.36+.61, exit 1). With the `alt2` pending list appended,
testing exactly the stated 29, pass 2 left zero, 9.36+.52,
exit 0. This was a pilot with the other tests assumed, and
did not decide if these cells would also be handled in the
ordinary scan. Worktree after `4e3d4fbc1a8c6598dbc841f9c222935da709b646`,
same paired build and inputs.

Compilation 3.79+.29/25. The ordinary run finished with
`unresolved atoms`, exit 1, 5083.52+69.80/6880. Starting with
13,678 cells, after each pass the saved counts are 10,272,
9,756, 8,528, 3,939, 3,530, 1,972, 1,689. All three additional
cells persisted through the ordinary scan. See the
[ordinary receipt](scan.json), 4,285 pending alarm descriptions
and 18,907 tests after expanding variants.
`reserved 265 17233631 4518`, `cross 3781466 772066240 43864555 684589760`.

## Supplement with 265 cells

After `4e3d4fbc1a8c6598dbc841f9c222935da709b646`, same upstream and
working changes above. Repeat the supplement command with `bw=work/reserved/paired`.
Generation of the ordinary receipt .18+.03/10, selection .55+.02/7.
The 72 edits leave 5,829 restrictions and bring the combined list
to 4,349 lines, touching 1,747 cells and requiring 18,971 tests.
The selected restrictions are identical to the last pilot at 263 cells.
The combined list of obligations and generated checker hash respectively
to `4602500cb118fac25fba9efea03591ae6902e35b0dce8cc579a9b6455afdcb2f` and
`275cb47f3e6a853e967d77fe9e047f096db355894d4aabb21203f508a4c06df0`.
Compilation 6.18+.19/25.

GNU supplement completed with exit 0, 2355.68+21.00/3990.
18,971 to 13,467 to 1,958 to 564 to 204 to 77 to 27 to **0**.
Raw output SHA-256
`57a5ec6e0b7ad477cd1b3211fd82635f187aa37565f41e1cc09e44a58fd5b6a3`.
The raw log includes timings and its hash
`1fc5afb4c3decc28a83970c7e8db79a31c5565d9f8fcdf0bb27ae5dbfd802ef9`
is not expected to be reproducible. The ordered 16,297 deferrals
without timings hash to
`a6926b587916b02ff5a1c60731a215c462e1934bf5ddf8393bbd651cd4bb3721`.
While the run was progressing, compared deferral keys in the
two cases through the early passes by matching row, cell, side,
history, rule and variant (.06+.02/4). The 13 failures in the
first run were all handled by the end of pass 1 in the second.
The conclusion uses all passes on the new inputs.

After `fcda5e8b63bc2c0af6a8c6779cd9295a8e4d87ad`, same upstream.
Rebuilt the receipt from these results with `ordinary.audit` and
`verify.collected` in a temporary directory, comparing both
generated sources to their pinned hashes and the three input
lists `pending,selected,combined` byte for byte (3.28+.06/12).
Result SHA-256
`606a90e6047c0f20b600b944cda8db1fb6aee5660ac90a66dee0e479c5d5f3f3`.

## Second supplement

```sh
(ulimit -t 5460;time env CXX=clang++ python3 -BS "$bag/verify.py" --cached-ranks "$t" --cross --sanitize > "$bw/second.json" 2> "$bw/second.log")
ret=$?;echo status=$ret;tail -8 "$bw/second.log";cmp "$bw/first.json" "$bw/second.json";shasum -a256 "$bw/"{first,second}.json
```

Second run completed with exit 0 at 4747.37+36.94/5460.
Clang C++17 with `-fsanitize=undefined -fno-sanitize-recover=all`,
reusing the ordinary, forward and landing results. Exact match
with the first report including the ordered diagnostic digest,
SHA-256 `606a90e6047c0f20b600b944cda8db1fb6aee5660ac90a66dee0e479c5d5f3f3`.
The final stage reduced 27 to zero. This second execution was
started before the additional Python assertions below were added.
The generated C++ and the computation of the report are unchanged.
The final assertions were also run separately.

## Additional checks during and after the second run

Worktree after `b84f719f79774e72f26f619b253a019e9983e837`, with the
same source pins. The four files in the original temporary cache
were no longer present after local midnight. Used the other prepared
copy at `work/detours/prepared` after checking all four SHA-256 values
against the pinned input record (.26+.09/6). This changes no input
data. The independently started second execution had its own copy.

The two initial root calculations (each .03+.01/5) used scale
$2^{40}$ from the raw chart, row 62405 in the raw rows, and
the direct prefix maps, first moving one multiplier in
$[.999,1.001]$, then both in $[1-1/3000,1+1/3000]$ with an
outward interval for the ratio. The latter check is in
[handoff.py](handoff.py). The initial import of all resolved
cells from ordinary diagnostics stopped on the final `unresolved
atoms` line (.03+.01/6). Exclude that line after verifying the
exit diagnostic. Completed .43+.03/6. Also tested the assertions
used by `ordinary.run` for a full scan and `verify.additional`
on the existing raw output .54+.05/7. The set equality includes
21,921 flags, 5,772 cuts and every ordinary pass. This is a
check of the partition and selection, not a replacement for the
inequality checks themselves.

```sh
t=work/detours/prepared
bw=work/reserved/paired
cmp "$bw/first.json" "$bw/second.json"
cp "$bw/second.json" "$bag/verification.json"
(ulimit -t 14;time python3 -BS "$bag/verify.py" --audit)
(ulimit -t 6;time python3 -BS "$bag/handoff.py" "$t" "$bw" "$wu/p1" "$delw/check/holes" | cmp - "$bag/partition.json")
python3 scripts/check_upstream.py
python3 -m unittest discover -s tests -v
python3 scripts/render_intervals.py --check
git submodule status -- upstream
```

After `ef7b5dd1fa8328fcc251a97a27dc2ba8340a8fbd`.
Audit 3.45+.05/14, independent partition .41+.03/6,
64 repository tests in 7.806 seconds, all passed, pinned
upstream clean and figure unchanged. Full verification was
performed in the stages recorded above. The combined `--legacy`
option in the README replays those stages including earlier
pinned computations. No separate second ordinary search on
the 265-cell input was used for the Clang check.

For the projection applications, repeated the earlier finite tests
with this same rank cache and the original alarms.

```sh
mrk=research/2026-12-29-marked-distance
axx=research/2026-12-29-twos
tub=research/2026-12-29-fiber-cut
(ulimit -t 12;time python3 -BS "$mrk/cycles.py" --pasts)
(ulimit -t 40;time env CXX="$w/cxx" python3 -BS "$axx/verify.py" --cached-ranks "$t" --alarms "$wu/p1" --check)
(ulimit -t 44;time env CXX="$w/cxx" python3 -BS "$tub/verify.py" --cached-ranks "$t" --alarms "$wu/p1" --check)
```

Passed, 1.59+.05/12, 11.53+.81/40 and 13.69+.60/44.
Same SDK warning. The two unchanged receipts hash to
`0acb2e573bc4fb9f0819d13ab9f504ab7796c839af36b5057f0d2db1e59933b3`
and `f9f95a58a60c434d9b78efc5139715daef44ec18126d124a6f11a4c9acaa9817`.
The full ordinary receipt hashes to
`6a290d6b88e25e00694ce235d820013f0628cad3702f4bedabcefc75e230dd23`.

The next question is closure at the two eight-digit exclusions.
The saved rank calculation and original Hazel table are premises
throughout. There is no claim of a new Lean verification.
