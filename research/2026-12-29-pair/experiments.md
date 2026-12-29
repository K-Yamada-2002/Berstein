# Two eight-digit cores

29 December 2026 UTC. Upstream `3d149dc34f94e67fee0bd2a9a51642a9ba8fd537`.
Base `307854867b35a1072acaa8688e2221731f1b5f6b` for the width diagnostic,
`049bfc046573532e27c8d14c9aca02493e3e80de` for the two-rule model
and the scripts. All runs local. CPU times are user + system /
per-process limit in seconds. Paths are relative to the repository
and the shell is zsh. Use the [original input cache](../2026-12-29-restart/experiments.md),
also used for the [five changes to the exclusions](../2026-12-29-trim/experiments.md).
`CXX` is the same GNU 14 compiler command with SDK 13.3 as there.

## First alarms

First a width diagnostic on five unactivated pairs
`(17,11312112) (21,21311231) (17,112131123) (20,12131123) (17,31323132)`.
Use `audit_landings.widths` on `(states,(),digits+(1,1,1),())` and
inspect the largest prefix lengths among the keys by rule. 778
boundary tests survived with at most five core digits, 3.69+.05/9.
For the actual model, require the single activating digit. It is
forced by the ordinary graph. Use just the first two cores.
Split the sources of the first one to isolate states 8 and 27.

```sh
d=research/2026-12-29-pair
out=work/pair
ix=work/trim/check
mkdir -p "$out"
prh=("$CACHE/chart" "$CACHE/rows" "$CACHE/bres" "$CACHE/lowres" \
     "$ix"/p{0,1,2,3,4,5,6} "$ix/holes")
python3 -BS "$d/pair_plan.py" "$CACHE" "$out/alarms" > "$out/plan.json"
python3 -BS "$d/pair_inverse.py" "$CACHE" "$out/alarms" > "$out/other.json"
python3 -BS "$d/build_pair.py" "$out" --cross
"$CXX" -std=c++17 -O3 -Wall -Wextra "$out/forward.cpp" -o "$out/forward"
"$out/forward" "${prh[@]}" < "$out/alarms" > "$out/f.json"
```

* The first planner (then named `signals.py`) took 28.32+.35/79,
  found 531,071 paths, 451 combinations, 661,954, 661,954 and
  505,253 marks for the three source sets respectively plus 80
  earlier deletions. 1,829,241 records, SHA-256
  `174e2a0613bf1db9c251aceb6d79f7df7167b9465bd124ab89602144e3a5ad23`.
* The initial independent run hit a module name collision with an
  earlier `signals` module (.08+.02/100). Renamed the file and
  clarified parentheses in the width comparison. Same computation.
  16.27+.35/100, unit $2^{120}$, 2,784,539 tests,
  1,821,747 required (658,604, 658,604, 504,539). All present.
* Generator .08+.03/8. Main source
  `1520aa5c5daea5a57f8471573b1cca2fff7b860ac4ad8470a1dc3431d3e43a40`,
  forward source
  `1916d396275cc9153d544e8664c45b1c4467db5192c86200687da17b0c738760`.
  Forward build 3.99+.38/21, with the same SDK warning, run
  10.02+.84/38. 117 states, 203 contexts, 2,523,073 hands and 97
  conditions. All 244,738,081 comparisons passed.

## Preparation for additional responses

Compute `Pair.graph()` and iterate the image starting at the entrances,
retaining the entrances, 24 times. 50 vertices and 126 edges total,
47 and 117 retained. `G.guard(RULES)` from [the guard
checker](../2026-12-28-escape/guard.py), .56+.04/8, 38 candidates,
only 38 to 40 attains the upper bound, pads of length at most four.
Generate `build_rescue.write` on the first single record, line 7 of
`alarms`, with `cross` false and true, 1.09+.06/9, source generation
only. This is a consistency check before deciding the full input.


## Small deterministic diagnostic

Take the full source in `build_pair.sources(True)[0]` up to the
first loop over alarms. Of the pending exclusions retain only the
keys `(i,z)` with
`(211*i+z)%401==0 || (1133776<=i && i<=1133778) || i==1372592 || i==559058`.
Test only the same subset of flags in that loop, continuing to
count all flags as read. Earlier conditions, including all marks
and restrictions to be avoided on arrival, stay in force.
This cannot verify the omitted obligations.

```sh
"$CXX" -std=c++17 -O3 -Wall -Wextra "$out/sample.cpp" -o "$out/sample"
"$out/sample" "${prh[@]}" < "$out/alarms" > "$out/sample.raw" 2> "$out/sample.log"
awk '$1=="fail"{print $2,$3,$4,$5,$6}' "$out/sample.log" > "$out/sample-pending"
python3 -BS "$d/build_rescue.py" "$out" "$out/sample-pending" --cross
"$CXX" -std=c++17 -O3 -Wall -Wextra "$out/rescue.cpp" -o "$out/rescue"
"$out/rescue" "${prh[@]}" "$out/sample-pending" < "$out/alarms" > "$out/mock.raw" 2> "$out/mock.log"
```

* Generate .10+.05/8, build 3.89+.37/25. 90.10+2.92/135, exit 1
  `unresolved atoms`. 40 flags deferred, 40 initial cells, then
  38, 38, 36, 23, 22, 17, 15. The two expensive 32 and 64 sweeps
  reduced this list by only seven cells.
* Generate .58+.04/10, build 6.81+.42/24. 9.94+.66/205.
  28 flags, 76 obligations. Only those 76 were treated as open,
  so this test presupposed responses to other flags. 6, 3, 0
  remained. The final audit exited 1 on `no second visits`,
  which requires each of four counters to be positive. The
  observed counters were 753727, 26305, 540, 0. No example
  of a previously resolved whole-cell exclusion at the second
  visit occurred in this sample. This run is not a certificate.


## Varying the order of tests

Use `early` formed by appending all records in the last three
`verified` arrays to `sample-pending`, retaining order and putting
the row and cell before every triple as in `fail`. 23 cells,
41 flags and 113 jobs. This models starting the supplement after
pass 4 instead of pass 7.

```sh
python3 -BS "$d/build_rescue.py" "$out" "$out/early"
"$CXX" -std=c++17 -O3 -Wall -Wextra "$out/rescue.cpp" -o "$out/rescue"
"$out/rescue" "${prh[@]}" "$out/early" < "$out/alarms" > "$out/reuse.raw" 2> "$out/reuse.log"
```

* First test with `depth=8;reuse_old=true;` changed to
  `depth=8;reuse_old=false;` in this source, repeating the direct visit.
  `early.cpp`, `early-check`, `early.raw` and `early.log` locally.
  Generate .56+.05/10, build 6.10+.34/24, run 59.02+1.39/115.
  102, 16, 6, 5, 2, 2, 2, 2 outstanding. Exit 1. Last unresolved
  `726001 200` via `1462657 13` and `748226 19` via `309560 11`,
  both rule index 1.
* With reuse as written, .55+.04/10, 6.21+.36/24, 9.06+.59/80.
  6, 3, 0 outstanding, 760 second-visit responses, exit 0.
  Because of the omitted obligations, such reuse only gives a pilot.
* Use `first_four` for the full sample-free trial. The original main
  source used above can be recreated by adding `--full` to the first
  `build_pair.py` command. Generating the shorter version with
  `--cross` took .09+.03/7, SHA-256
  `d6320afc793587b8f07717f8987a8769483135082d75632259dbe990501c0a38`,
  identical forward source. The omitted sweeps have no role as long
  as all the resulting open flags are tested by the supplement.

## Digits

Prefix each core with the shortest suffixes of the past that force
its ordinary start state. Enumerate by prepending single digits
to an empty past, from all ordinary sources. Stop at depth 12 if
not already determined or excluded (this cutoff was not needed).
`literal.audit` with the eight resulting words and `RULES` took
1.15+.05/9. With the six earlier bans included this gives 136
states, 333 edges, 138 pairs and 339 transitions. `G.q.exact10`
gave the two terms at the maximum.

From state 16 take the closure under all edges and do the same from
the two roots. For each of these state sets test all words for
which deleting the first digit enlarges the possible ending set.
Record missing children when deleting the first digit makes the
word possible. 19 minimal absent words both ways, .56+.04/8.
Testing just the eight beyond Hazel with `literal.graph`, `OLD=()`,
`literal.equivalent` and `literal.height`, 1.12+.03/8, gave 105
states, 259 edges, 107 pairs and 265 transitions.

`python3 -BS "$d/pair_guard.py" > "$out/guard.json"` initially
tripped the length assertion because words where the two state
sets became equal at length 16 were added to the queue (1.01+.04/13).
Drop identical sets on insertion as in the diagnostic. 1.55+.03/13,
178 prefixes, longest 15, all checks passed.


## Input files and entry

`first.arguments(out)`, `first.hashes()` and
`first.history(out/"holes")`, .12+.03/8. The two ordinary
sources without and with the fractional sweep have SHA-256
`81e89c52051c436f1c7d6d258be40297acf3bf8bc0a58cb24ae5b0206871d15a`
and `d6320afc793587b8f07717f8987a8769483135082d75632259dbe990501c0a38`.
The 5,772 exclusions have SHA-256
`a49bb5b65a7378456098c30ee74fc1357c16f7f721a01a76b22d8139a98defda`.

```sh
python3 -BS - "$d" "$out" "$CACHE" "$ix" <<'PY'
import sys
sys.path.insert(0,sys.argv[1])
import first as a
r,c,x=map(a.Path,sys.argv[2:])
with a.TemporaryDirectory() as raw:
    p=a.Path(raw)
    d,args=a.prepare(p,c)
    assert d['plan']==a.json.loads((r/'plan.json').read_bytes())
    assert (p/'alarms').read_bytes()==(r/'alarms').read_bytes()
    assert all(t.read_bytes()==(x/t.name).read_bytes()==(r/t.name).read_bytes() for t in args[4:])
    print(d['entry'],a.hashes())
    (r/'proof.json').write_text(a.json.dumps(d,indent=2)+'\n')
PY
```

28.71+.63/114. Rebuilt chart and rows, checked all four digests
including the two previous rank reports. Identical plan, alarm file,
seven prefixes and restrictions. The interval from 4.31106841
to 4.312 used only row 62405, bin −26, cells 22 through 198.


## First complete scan through four passes

Use the inputs just checked. The temporary cache was replaced by
`work/detours/prepared`, again with the four checked hashes.
Current base `ef7b5dd1fa8328fcc251a97a27dc2ba8340a8fbd` at start.
For `prh` use `ix=$out` with the reproduced seven prefixes and
restriction file. The cross source uses the arithmetic comparisons
in `build_pair.audit`.

```sh
python3 -BS "$d/build_pair.py" "$out" --cross
"$CXX" -std=c++17 -O3 -Wall -Wextra "$out/main.cpp" -o "$out/main"
"$out/main" "${prh[@]}" < "$out/alarms" > "$out/c.raw" 2> "$out/c.log"
```

Build 3.92+.46/22 and run 2568.47+31.62/6100. Exit 1 on
`unresolved atoms`. 14,687 refused flags plus 5,772 exclusions.
13,566 initial cells, then 13,232, 13,103, 12,219 and 7,278.
Generate [scan.json](scan.json) and [pending.txt](pending.txt)
by the following steps in the `first` module after reading
`proof.json`, `other.json`, `f.json` in `out` as `d,other,forward`.

```py
raw=(r/'c.raw').read_bytes()
log=(r/'c.log').read_bytes().splitlines()
result=receipt(d,other,forward,raw,log,r/'holes',r/'pending')
assert PLAN.filehash(r/'alarms')==d['plan']['sha256']
assert PLAN.filehash(r/'main.cpp')==result['sources'][1][0]
PENDING.write_bytes((r/'pending').read_bytes())
SAVED.write_text(json.dumps(result,indent=2)+'\n')
```

3.09+.05/24 and `python3 -BS "$d/first.py" --audit` 1.58+.02/15.
The open list has 11,511 flags and 31,809 history tests, SHA-256
`3019d27aa9f1828e9a09d22ae8d86181652a367c9a19a3460634c89a05d43fae`.

## First supplement

```sh
python3 -BS "$d/build_rescue.py" "$out" "$out/pending"
"$CXX" -std=c++17 -O3 -Wall -Wextra "$out/rescue.cpp" -o "$out/rescue"
"$out/rescue" "${prh[@]}" "$out/pending" < "$out/alarms" > "$out/s.raw" 2> "$out/s.log"
```

Source `1786a9ce9c5b1259a1678ab8f3363212585ca557acc7679c016f32f964822c62`,
.53+.03/10.

Build 5.79+.38/28, same warning. The inverse helper originally named
`independent.py` could be shadowed on import from the new trial.
A module check (.09+.02/5), rename to `pair_inverse.py` and new
`first.py --audit` (1.83+.04/8) leave the result unchanged.

Read completed passes using [pair.py](pair.py). Only the terminating
`end pass` and completed JSON object for a pass count. First parser
check after four complete passes .17+.04/8, 1,421 pending. After
five complete passes, run the following in `pair` with `root=Path(out)`.

```py
assert first.PLAN.filehash(root/'rescue.cpp')==SOURCE
record=summarize((root/'s.raw').read_bytes(),(root/'s.log').read_bytes())
assert len(record['rounds'])==5
SAVED.write_text(json.dumps(record,indent=2)+'\n')
```

.17+.04/5, then `python3 -BS "$d/pair.py" --audit` 2.07+.03/9.
Five passes retained 24,703, 3,473, 2,008, 1,421 and 842 of
31,809 jobs. Ordered deferrals digest
`9f2f8d23e08b6abeb9c5f780d49bd41253341b90725f0e2d77c39ea7b8e65fbe`.
The last list has 748 different lines, 615 cells, rule counts
248, 566, 25 and three exclusion tests. Count first unverified
parent pairs by taking the row number after `via` in the `uncovered`
lines immediately before `defer 4` and applying `divmod(row//838,42)`.
Of the 566, 360 have 33 in the pair and 128 have 13 (overlap
permitted). 92 of the 842 stopped without a `stuck` box.
.13+.03/6 including a comparison of line and variant with
the saved list.

## Stop and checks

The GNU run took 6075.62+58.22/6120 and returned status 152 on
the local CPU limit during pass index 5. Dispatch can exceed
the nominal CPU limit slightly. There were 332 deferral lines
so far for that pass including line 5446, variant 0. No final
count for it. The receipt uses the first **five** passes only.
Reapplying `summarize` to the final raw prefix and the full log
and comparing with the saved result took .17+.03/6.

At `b81ea4e5bbd1d508c31f27fd25ebbfbeeea6775b` with these scripts,
regenerate the independent results using the renamed helper.
This also checks that its import resolves to the intended code.

```sh
python3 -BS "$d/pair_inverse.py" "$CACHE" "$out/alarms" > "$out/inverse2.json"
cmp "$out/inverse2.json" "$out/other.json"
python3 -BS "$d/pair.py" --audit
```

14.69+.17/42, byte-identical. Audit 2.08+.03/8. Neither audit
repeated the several thousand seconds of search. The full
reproduction command in the README stops the supplementary loop
after the five completed passes and expects exit 1, followed by
an exact comparison of the progress report. Next investigate
earlier triggers and split the two cores by their dangerous
continuations. No change to any verified interval.
