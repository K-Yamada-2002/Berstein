# Adjusting restricted arrivals before a restart

29 December 2026 UTC, base `2d7d427ca46f62498eba38f0f082e038a15100ab`,
then `307854867b35a1072acaa8688e2221731f1b5f6b` for the verification.
Pinned upstream `3d149dc34f94e67fee0bd2a9a51642a9ba8fd537`.
Times are CPU user + system / limit in seconds. All tests were local,
one process per cover. Untracked names in the pilots below refer to
temporary diagnostic files. The [cut list](cuts.py) used by the
verification is generated separately.

## Increasing one restriction

Use `p=work/prehistory`, `x=work/trim`,
[the prehistory test](../2026-12-29-prehistory/experiments.md)
with the unconditional language (`MATCH=`) and settings D of
[the centering log](../2026-12-29-window/experiments.md), including
`POINT=16000 START=5 LEFT=7 STEP=3`. Use the [per-bin projection
and retry](../2026-12-29-slabs/experiments.md) as in `redo`.
All the sampled jobs are open together. Assume responses for
everything else. Thus success on a smaller sample need not persist
after enlarging it. These runs all exit 1 by design.

In `redo.cpp` just after loading the open list, modify the
fractional interval $[0,12]$ for `(1133776,53,1,0,2)` to $[0,K]$
in units of $1/1024$ of cell 53, append its response as `4000 0`.
Use the original list of 5,769 restrictions during setup.
`LEG` is all 21 pairs from `eleven.SIMPLE`, sorted as
`source word` (generated with `climb.LEG`, .52+.03/5).
The value $K=1024$ was a diagnostic with a whole cell still
represented as a fractional cut, not used in the replay.

```sh
python3 -BS "$p/delta.py"
"$CXX" -std=c++17 -O3 -Wall -Wextra "$p/delta.cpp" -o "$p/delta"
env FROM=1 TO=2 SUBSET="$list" K="$k" MATCH= LANGUAGE="$lang" \
    "${settings[@]}" "$p/delta" "${args[@]}" < "$u/p1" > "$out" 2> "$out.log"
```

Generate and build .02+.01, 5.99+.31/23 with the same SDK
linker warning as before. Let `six` mean variant 1 of pending lines
765, 766, 2244, 2245, 3591, 3592 in the [previous list](../2026-12-29-restart/pending.txt).
`seven` adds `4000 0` and `ten` adds `359 1`, `1646 0`, `2030 0`
to `seven`. For `p46` include variants 2 through 7 of `six` as well.

|Run|Language|K|Jobs|Passed|CPU / limit|
|---|---|---:|---|---:|---|
|u14|p8|14|4000 0 and 765 1|2/2|10.21+.49/80|
|v14|p8|14|seven|1/7|23.28+.56/85|
|v20|p8|20|seven|7/7|14.69+.44/95|
|e20|LEG|20|ten|4/10|33.58+.59/120|
|max1024|LEG|1024|4000 0|1/1|9.76+.50/65|
|w64|LEG|64|p46|40/46|59.95+.81/160|

The next failing parent included row 1133777.

## Moving up to earlier parents

The next local generator overlays the successive edits in `EDITS`
after the open list has been loaded. For a previously absent key
call `hist.add` and mark the row subdivided and not clean.
Append one job per edited cut with numbers starting at 4000,
variant 0. Use `a,b,c` for the first three, first four and all
five changes.

```sh
python3 -BS "$x/pilot.py"
"$CXX" -std=c++17 -O3 -Wall -Wextra "$x/pilot.cpp" -o "$x/pilot"
env FROM=1 TO=2 SUBSET="$list" EDIT="$x/$file" MATCH= LANGUAGE="$p/LEG" \
    "${settings[@]}" "$x/pilot" "${args[@]}" < "$u/p1" > "$out" 2> "$out.log"
```

Generate and build .01+.01, 5.83+.29/23. To make `g` take the
variant-1 failures via parents 1133776–1133778 in the old `f0`
log. Match the first two fields and the rule of each pending line
with the fields after `uncovered`. Add `359 1`, `1646 0`, `2030 0`
and the three edited jobs (.02+.01/6). The 22 selected lines are

```text
733 734 736 737 765 766 768 769 2241 2242 2244 2245
3545 3546 3548 3549 3585 3586 3588 3589 3591 3592
```

|Run|Edits|Sample|Passed|CPU / limit|
|---|---|---|---:|---|
|pa|a|seven, 4001, 4002, 2030|10/10|15.97+.46/80|
|ga|a|g|23/28|41.92+.76/140|
|gb|b|g with 4003|27/29|28.91+.63/115|
|gbb|b|4001, 4003|0/2|14.64+.51/78|
|gc|c|4001, 4003, 4004|3/3|9.85+.50/82|
|kc|c|g with 4003 and 4004|30/30|23.90+.51/110|

All five deferrals in `ga` went through row 1372592, and
both in `gb` went through 559058. The first changes did not
suffice even in these small samples. To handle the changes of
the available landings we recompute the original responses from
the beginning and include **all** remaining tests together.

## Initial scan

`CACHE` contains the four input files used by the [restart
replay](../2026-12-29-restart/experiments.md) with the same
digests. `u=work/run` and `u/p1` is the old alarm list
(SHA-256 `587950b23f475a37490331863f15b54149a739a24dfa4e1d347ee9717db44d21`).
`CXX` is the GNU 14 command with SDK 13.3 in the earlier log.
Run from the repository top level with zsh.

```sh
d=research/2026-12-29-trim
g=research/2026-12-28-run
ix=work/trim/check
mkdir -p "$ix"
python3 -BS "$d/cuts.py" > "$ix/holes"
python3 -BS "$g/build_run.py" "$ix" --cross
prh=("$CACHE/chart" "$CACHE/rows" "$CACHE/bres" "$CACHE/lowres" \
     "$ix"/p{0,1,2,3,4,5,6} "$ix/holes")
"$CXX" -std=c++17 -O3 "$ix/main.cpp" -o "$ix/main"
"$ix/main" "${prh[@]}" < "$u/p1" > "$ix/c.raw" 2> "$ix/c.log"
```

The cut generation and the C++ generator took .03+.02 and
.07+.02/9. The main source is the unchanged two-way subtraction
check `670d29790b786ef228dcaa19ebe0818fbbc487133f1656275b9f81e761301042`.
The first stage needs to report `unresolved atoms` and return 1.
This is a deliberately incomplete scan with the list of the
outstanding obligations as part of the output.

While the scan was running, generate both supplement sources
from `build_trim.write(ix, restart.PENDING, cross)` as a test with
the old counts. An initial wildcard-import diagnostic had a
name collision on `w` (.98+.04/9), then named imports worked
(1.46+.03/9). No cover used those counts. Check `scan.history`
against the previous histories and `scan.diff` and `rebuild`
on the previous pending jobs (2.30+.04/9). Route 0 now has
116 restrictions after one digit (104 fractional), 298 after
two (240 fractional). A preliminary log comparison during
the run used .05+.02/4.

```sh
clang++ -std=c++17 -O3 -fsanitize=undefined -fno-sanitize-recover=all \
    "$ix/forward.cpp" -o "$ix/forward"
"$ix/forward" "${prh[@]}" < "$u/p1" > "$ix/forward.json"
python3 -BS - "$d" "$ix" "$CACHE" "$u/p1" <<'PY'
import sys
sys.path.insert(0,sys.argv[1])
import scan
from pathlib import Path
import json
r,cache,alerts=map(Path,sys.argv[2:])
saved=scan.restart.audit_input()
assert json.loads((r/"forward.json").read_bytes())==saved["forward"]
for k,v in scan.old.d.plan.PINS.items():assert scan.old.d.plan.filehash(cache/k)==v
for i,head in enumerate(scan.old.n.headers()):assert (r/f"p{i}").read_bytes()==head
assert scan.old.d.plan.filehash(alerts)==saved["trial"]["plan"]["sha256"]
assert scan.old.opposite.audit(cache,alerts)==saved["landings"]
PY
```

4.00+.45/24, 20.19+.41/50, 24.50+.66/120. Checked all 244,738,081
history tests anew, recomputed the first landings from the opposite
coordinates and checked all four input digests, seven headers and
the alarm list against the previous record. All matched.


The GNU build took 3.68+.27/21 with the earlier SDK linker
warning. The complete ordinary run took 5127.63+59.75/6820.
As expected the scan returned 1 after `unresolved atoms`.
The fractional check counters were
`3794239 794103908 46276748 702961458`. There were 21,832 first
deferrals and 13,646 cells after adding the 5,772 exclusions.
The following are exact counts. Times mark pass entry.

|Resolution|Length|Cutoff|Local|After|CPU at entry|
|--:|--:|--:|--:|--:|--:|
|16|8|6|0|10242|1706.9|
|16|12|6|0|9725|1747.23|
|16|12|5|0|8495|1857.57|
|16|12|5|1|3860|2071.11|
|16|12|4|0|3456|2541.3|
|32|14|4|1|1814|2745.9|
|64|16|4|1|1540|3901.29|

```sh
awk '$1=="fail"{print $2,$3,$4,$5,$6}' "$ix/c.log" > "$ix/new-pending"
shasum -a256 "$ix/c.raw" "$ix/new-pending"
cmp "$ix/new-pending" research/2026-12-29-restart/pending.txt
python3 -BS "$d/scan.py" "$ix" > "$d/scan.json"
cmp "$ix/pending" "$ix/new-pending"
```

The first comparison reports a difference on line 1132 as
expected. SHA-256 of raw JSON and pending rows respectively

```text
1048a37a403e76f627ee930b21f4d720c69f90d12016f56e62bdd4331f892db9
05f55bb0cd1df4bba9719f2a3d6f0db390c3634f4144d3e853edd983e322a9bc
```

The first version of `open_list` matched the diagnostic `unresolved
atoms` as a cell number (.11+.04/9). After checking the last line
separately, generation .16+.02/9, byte comparison passed.
`scan.audit(ix/"holes",ix/"pending2")` and a byte comparison with
`ix/"pending"` passed (.13+.02/12). The list has 3,911 flags or
exclusions, including 1,131 of rule 6 and 1,233 of rule 9.
Expanding those into seven histories gives 18,095 jobs.

Compare the contents of the `verified` arrays keyed by `(row,cell)`
in `u/bench/f0.raw` and `ix/c.raw` (.04+.01/4).
The common cells in each pass have identical lists.
In the fourth pass 1179866/194, 1195624/189 and 1457616/50 were
no longer accepted but 559058/3 was new. The sixth lost
632206/31, 769438/24 and 1133778/53. The seventh regained
1179866/194. Thus five former successes were lost. Together with
the newly imposed restrictions at 1133777/53 and 1372592/173
these account for the seven extra cells.

## Testing the unrestricted eleven prohibitions

The background now has all 21 pairs. From roots 1 and 32 take
the forward image under all edges and add both roots back, 24 times.
The set of 77 vertices is already forward invariant, with 191
internal edges. Compare the exact values from `eleven.VALUE`
and `postwindow.VALUE` by evaluating at 95 decimal digits for
display (.57+.05/8). The enclosing bounds in the guard checks
are rational.

## Finite rewrites for the five changes

The background and all 2,512,758 alarms are unchanged during
these passes. Build the [supplement](build_trim.py) for all
18,095 tests, invoking [per-bin clipping](../2026-12-29-slabs/README.md)
and a second attempt on a final box with back limit 21.

```sh
python3 -BS "$d/build_trim.py" "$ix" "$ix/pending"
"$CXX" -std=c++17 -O3 -Wall -Wextra "$ix/trim.cpp" -o "$ix/trim"
(ulimit -t 2800
 time "$ix/trim" "${prh[@]}" "$ix/pending" < "$u/p1" > "$ix/s.raw" 2> "$ix/s.log")
awk '$1=="defer" && $2<6{print $1,$2,$3,$4,$5}' "$ix/s.log" | shasum -a256
```

The trial started on `049bfc046573532e27c8d14c9aca02493e3e80de`.
Generation .52+.02/10, GNU 14 build 5.93+.39/25 (same linker
warning). Generated SHA-256
`aafa7559b8b22cc413999548eb8887f8f58dc541d24fe818cb97685bac9eef0a`.
**Incomplete**. 2786.93+17.30/2800. The CPU limit stopped the program
during pass 6 with status 152. Pass numbers begin at zero.
The last complete result was 184 pending tests.

|Pass|Input|Deferred|Visits|CPU at end|
|---:|---:|---:|---:|---:|
|0|18095|13045|0|52.3333|
|1|13045|1878|430521036|453.606|
|2|1878|633|447410068|835.977|
|3|633|306|269860138|1099.56|
|4|306|211|283994038|1428.73|
|5|211|184|373126072|2003.51|

There were 16,257 deferrals in complete passes. The digest of
the five fields above is
`a80d902f97c6eccf21d39584f043cd2c58554dc4e22dc068aa28e67041929361`.
Counts from the flushed JSON prefix and the grouping below were
also checked in Python (.05+.02/4).
Read the parent row after `via` on each `uncovered` line before
the corresponding deferral. In pass 5 the counts were

```text
1372591 54   288640 21  1372590 20   313796 18
 389184 15  1357542 13  1348787 12  1357585  8
 487029  5   463725  4  1370432  3  1357929  3
 459541  3  1360439  2   947009  2  1372592  1
```

Pass 6 had emitted 134 deferrals when interrupted. In particular
line 359 history 1 deferred via row 288640. It passed in the
much smaller `kc` pilot. The old responses considered available
in that pilot depend on its smaller unresolved list. No conclusion
of impossibility is drawn. The exact cover for this set of five
edits remains open. There is no successful `verification.json`
for this run.


The compact [record](prefix.json) was made with `trim.summarize`
on the flushed bytes and log (.11+.04/9). It only uses complete
passes. `python3 -BS "$d/trim.py" --audit` passed (2.77+.03/13).
The six-pass-only replay command in the [README](README.md)
is provided for optional comparison. The recorded calculation
used the eight-pass source above and stopped during the seventh.
