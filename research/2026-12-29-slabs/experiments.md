# Per-bin projections and longer rewinds

29 December 2026 UTC. Start `7c2047416fd4dc6be6ecafc768bd53571e34820b`.
The work in progress on the [restart](../2026-12-29-restart/experiments.md)
and [centering](../2026-12-29-window/experiments.md) pilots supplies the
local inputs, names, ranks and compiler. The proof files for those methods
are in `b1b5fb6e3329be2f1c380e3e3181df1df720e871` and
`2d7d427ca46f62498eba38f0f082e038a15100ab` respectively.
Upstream `3d149dc34f94e67fee0bd2a9a51642a9ba8fd537` unchanged.
Times are user + system CPU seconds / limit. Each search or
replay is single-process. All subsets are diagnostic only.
A successful sample still ends in a diagnostic, exit 1.

## Inputs

The trial names `p8,c5`, open subset `p8.6.in`, boxes `r5.requests`,
settings `mQ`, `args`, `u` and `w` are from the centering log.
`s=work/slabs`. `slice` uses [combine.py](combine.py) on `tandelta`.
The added code [slabs.hpp](slabs.hpp) is the projected-band test.
The locally generated `redo` does the same to `tangent` and, inside
`try_move` on a last unresolved box, uses [retry.hpp](retry.hpp) with
the identical input, counting the extra trial and nodes. It installs
S0 for that one attempt then restores every changed setting.

```sh
python3 -BS research/2026-12-29-slabs/combine.py "$w/tandelta.cpp" "$s/slice.cpp"
"$CXX" -DRESTART_SAMPLE -std=c++17 -O3 -Wall -Wextra "$s/slice.cpp" -o "$s/slice"
python3 -BS "$s/redo.py"
"$CXX" -std=c++17 -O3 -Wall -Wextra "$s/redo.cpp" -o "$s/redo"
env TRACE=1 POINT=16000 START=5 LEFT=7 STEP=3 FROM=1 TO=2 \
    SUBSET="$boxes" MATRIX="$matrix" LANGUAGE="$w/$name" \
    "$s/slice" "${args[@]}" < "$u/p1" > "$out" 2> "$out.log"
```

`slice` generation .02+.01 and compilation 6.91+.45/25,
`redo` .03+.01 and 7.76+.50/31. Duplicate diagnostic macro in
the first compile and the same local SDK linker warning as before.
[Parameter rows](pilots.txt) use a name followed by the settings
`CAP MAX SUB DEG MID TURNS BACK FIRST EARLY RETRY DELAY TRIM SOON PRIO
STRIDE SECOND DIR REV ALT WIDE PRE HIST` and a diagnostic relaxation.
`mL` is L0–L6, `mD` S0–S3, `mH` H0–H4, `mN` N0–N4. `mB` consists of
the nine remaining rows. It is an intentionally invalid control.
After a divergent replacement the final entry 1 also permits
arbitrary weights, 2 permits nondecreasing total length, 4 permits
equal weight. No theorem uses any of those relaxations.

## Samples

* `c5,r5.requests,mQ`, 25.24+.94/57. P5 and Q1–Q3 all deferred
  765. Only Q1–Q3 passed 766. `python3 -BS "$s/scenario.py" c5 c5.sq.log`
  (.77+.06/7, then .85+.03/7 after removing two counters from
  the exported requests) checked the five first failed subboxes.
  The diagnostic used 30 hull steps and at most 26 reversed digits.
  It removed 157 units at the lower x endpoint for 766 and 186
  at the upper y endpoint of the last box. All other endpoints
  were unchanged, in units of $2^{-40}$. The four requests for
  765 form `local`.
* `c5,local,mL`, 12.49+.74/45. With maximum back lengths
  0,2,4,6,10,16,22, the counts passing were 1,1,2,2,2,4,4 out of 4.
  The last setting used lengths 12,3,0,12. On the whole first
  box, `c5,r5,mD` with `CASE=765`, 15.93+.77/42, all four passed,
  using 14 steps back.
* Whole flags `p8,p8.6.in` with `FROM=1 TO=2` and
  `POINT=16000 START=5 LEFT=7 STEP=3`. First run `tangent` from
  the centering experiment with S0 and `TIGHT=1 SHORT=19000
  TOTAL=18900000 BOX=53000`, 29.27+.77/98. Six remained.
  Next run `redo` with D of the centering experiment, 50.59+.95/118.
  Of 12 additional attempts, 6 passed individual boxes.
  Six **flags** remained, now with a different unresolved box.
* `python3 -BS "$r/targets.py" ../window/p8.14`, then
  `head -1 "$w/p8.14.requests" > "$s/r7"` with `r=work/restart`.
  The [request](r7.txt) gives line, history, hands, interchange,
  rank, states, relative sign, ratio range, two shape ranges, side,
  tag and height endpoints. For `p8,r7` all of `mH` (17.11+.66/69),
  `mN` (14.52+.79/66) and `mB` (16.99+.74/51) deferred 765.
  The parent is row 1133776, rank 5. The lower height endpoint is
  $(53+12/1024)/208$ in normalized coordinates, immediately after
  an existing restriction. These failures do not exclude a cover.

## Small test of the code

At `2d7d427ca46f62498eba38f0f082e038a15100ab`, the rational example
passed. The first extraction looked for a nonexistent `visit` method
(.03+.02/8). Stopping before `one_pair` and supplying distinct child
state indices, `CXX=clang++ python3 -BS research/2026-12-29-slabs/example.py --cpp`
passed (.44+.46/8), including the C++ code with undefined behavior
detection. The cut is 1 and the two outer cuts are $1/2,2$.
