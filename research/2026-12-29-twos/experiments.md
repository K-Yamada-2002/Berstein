# Looking for a universal sufficient digit condition

29 December 2026 UTC. Berstein `049bfc046573532e27c8d14c9aca02493e3e80de`,
upstream `3d149dc34f94e67fee0bd2a9a51642a9ba8fd537`.
Use the [window input set](../2026-12-29-window/experiments.md)
with its SHA-256 checks. `CACHE` is the directory with `rows`,
`chart`, `bres` and `lowres`. `PLAN=work/run/p1` is the
[old alarm file](../2026-12-28-run/marks.py). `CXX` denotes the
same local GNU 14 wrapper with SDK 13.3. All times below are
user + system / CPU limit in seconds. Here `$HOLES` means the 5,772-cut trial file, as used in the pilots.
Only the final integer
checks are used as proof. Names under `work` are temporary.

## Exploratory checks

* Start at state 16 on both arms. Check `rows`, the alarms for
  eleven rules and for the two cores, and the 5,772 cuts, first
  on the equal-width rows 576962,577381 (1.61+.04/9), then all
  838 rows (1.25+.05/9). No alarm or cut. A floating calculation
  of the distance to the edges of the band for ratios at least
  .4 gave over 18/208 (.14+.03/6). A graph and row check took
  1.50+.06/9.
* `python3 -BS work/twos/twoprobe.py "$CACHE" "$HOLES" "$PLAN"`,
  fixing one arm to all twos, varied its position against a
  fixed boundary in the other arm. With 400 angles per sign
  there were uncovered heights at every state (1.67+.05/15).
  Taking 503 possible final words up to length 6 (1.44+.04/9)
  and 12,140 all-hand entries from the alarm file by `awk`
  (1.36+.01/14), `last.py "$CACHE" work/twos "$HOLES" 216 4`
  reduced the 14,688 samples to 1,765 with the empty word and
  left 1,739 at lengths 1 to 4 (2.64+.10/55). These are tests
  of particular choices at one boundary.
* Use every possible next digit on the opposite arm, rejecting
  any point which would have been in a usable band at any
  boundary. The temporary `route.py` built the graphs for
  window, eleven and pair (W,D,T below), costs and a conservative
  list of 450 blocked entries (1.94+.04/12).
  `walk.cpp` with floating enclosures built in 1.41+.32/18.
  `work/twos/walk "$CACHE" work/twos/d.g work/twos/block 320 12`
  gave an empty set after 8 updates (.44+.19/35).
  At `250 20 0.0001` on W,T,D the steps were 14,8,8
  (.60+.22, .50+.21, .46+.17/18).
* Test the fixed-point cell, rates for 3 through 8 twos and all
  one-digit width bounds by `Chart` (.11+.02/12). The first
  version of `track.cpp` charged at least one unit even for
  a shift by zero and required the upper rate below .172.
  Build .95+.33/15. Inputs by `testint.py "$d" "$CACHE" work/twos h f B`
  (.11–.17 + .00–.01/6). Each run .35–.73 + .13–.25/18
  or /14. Triples `6 6 320`, `4 4 320`, `3 4 460`, `3 3 640`,
  `4 3 640`, `3 3 160` gave budgets 17/9/9 in W,D,T order.
  `3 2 380` gave 17/12/9. `2 3 420` and `2 2 420` stopped on
  the .172 check (the upper bound was about .172028).
* Set .173 instead, use four sweeps and allow a zero shift
  within the current budget. Build 1.15+.29/15. Input
  .12–.13+.01/5, run .40–.79 + .13–.19/14.
  Triples `3 3 160`, `3 2 300`, `2 3 320`, `2 2 360` gave
  11/6/6, 11/8/6, 11/6/6, 12/8/6. In W one must also reach
  the exact vertex $o$, for which two previous digits are
  insufficient. All these trials ignored this question.

## Exact checks

```sh
d=research/2026-12-29-twos
x=work/twos
python3 -BS - "$d" "$CACHE" "$PLAN" "$x" <<'PY'
import sys
from pathlib import Path
sys.path.insert(0,sys.argv[1])
import branches as b
from constants import Chart
r,p,x=map(Path,sys.argv[2:])
c=Chart(r)
a,h=b.needed(p)
print(len(h),c.seed())
for name in b.CONFIG:
    data,info=b.instance(name,c,a,h)
    print(name,info)
    (x/(name+".in")).write_bytes(data)
PY
for j in window eleven pair
do "$x/track" "$CACHE" < "$x/$j.in" > "$x/$j.json"
done
```

Generating all three input files (3.76+.08/22) gave 268
relevant deleted cells. Direct runs (.61+.19, .43+.15, .40+.13/15)
gave budgets 11/6/6. Using `Chart.next[:34]` and starting with
$[0,1]$ at each state, the convex hulls after 20 steps first
fit the original shape intervals (.03+.01/4). A separate
one-step invariance test passed (.02+.01/4). These checks are
in `Chart.past`, together with the inequalities for the seed
(.06+.01/4 for this test). The settings have been fixed since.

```sh
CXX="$CXX" python3 -BS "$d/verify.py" --cached-ranks "$CACHE" \
    --alarms "$PLAN" > "$x/ref.json"
cp "$x/ref.json" "$d/verification.json"
CXX=clang++ python3 -BS "$d/verify.py" --cached-ranks "$CACHE" \
    --alarms "$PLAN" --sanitize --check
shasum -a256 "$d/verification.json"
```

First GNU and Clang comparison passed (12.08+.91/32,
13.23+.64/43). GNU linker warning about SDK version as before.
Clang warned about unqualified `move`. Qualified both calls
and widened the diagnostic counters. GNU 11.73+.87/32,
Clang with undefined-behavior detection 12.58+.53/43, both
successful and identical, including all steps. SHA-256
`96a21a954a8529590b37c3f9752b06b9d1571d57403e2ea0e182e2c88a289d2e`.

After stripping a blank line at EOF in the driver, both tests
were repeated (12.08+.85/32, 12.96+.68/43). They agreed. Only
the driver digest changed. Final SHA-256
`0acb2e573bc4fb9f0819d13ab9f504ab7796c839af36b5057f0d2db1e59933b3`.

The base cover for W was independently checked at
`2d7d427ca46f62498eba38f0f082e038a15100ab`. Here the source
and recorded digests of that cover are checked anew. D and T
need their own full cover before applying these implications.
The remaining conceptual question is how to obtain an interval
in a sufficiently low background, for instance cp35.
