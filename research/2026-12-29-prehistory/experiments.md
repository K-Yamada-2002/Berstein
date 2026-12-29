# Preceding and following digits at a peak

29 December 2026 UTC. Pilot base `cc464af683090c17b986caa100a1ce412f16be89`.
Centering work then in progress was saved in
`2d7d427ca46f62498eba38f0f082e038a15100ab`, which is the base
for the general results. Upstream `3d149dc34f94e67fee0bd2a9a51642a9ba8fd537`
pinned throughout. Times are CPU user + system / limit in seconds.

## History experiment

Use the local trial names, arguments and compiler from
[per-bin projection](../2026-12-29-slabs/experiments.md)
and [centered windows](../2026-12-29-window/experiments.md).
In this section `p=work/prehistory`, `w=work/window`,
`u=work/run`. Start with `c2`. At ordinary state 8, start
one more forbidden word `21131211221` followed by $n$ digits
of `22113121123132313231` only when the last $k$ digits since
the root are the reversal of the first $k$ digits of
$312131133(1323)^\infty$. The optimum theorem uses this convention.
The auxiliary pilot using several words labelled `p8` instead
changed its own list and could also weaken `c2`. It is excluded
from the theorem.

A scan with `climb.py` on `c2,c3,c4,c5,p8`, reading the extremal
tails repeated 5 and 4 times, took .67+.03/8. Repeating with
9 periods each (.76+.03/6) gave the old `2113121122` from 8
starting three positions before the extremal 3 for `c2,c5`.
This suggested changing the postconditions there.
The local `pre.py` crossed the ordinary graph and unfinished bans
with the longest matching suffix of the chosen past. A first sweep
of $k$ and $n$ used the two commands below, 2.19+.03/9 and
1.47+.05/7. The approximate height for $(k,n)=(6,4)$ was
4.31155180985, for $(9,4)$ 4.31155234768.

```sh
python3 -BS "$p/pre.py" 0,4,6,8,9,10,11,13,15,18 4 6 8 p8
python3 -BS "$p/pre.py" 0,6,7,9 5 7
python3 -BS "$p/lift.py" slice redo
"$CXX" -std=c++17 -O3 -Wall -Wextra "$p/slice.cpp" -o "$p/slice"
"$CXX" -std=c++17 -O3 -Wall -Wextra "$p/redo.cpp" -o "$p/redo"
env FROM=1 TO=2 SUBSET="$subset" MATCH="$key" LANGUAGE="$p/$n" \
    "${settings[@]}" "$p/redo" "${args[@]}" < "$u/p1" > "$out" 2> "$out.log"
```

The local generator modified the projected pilots, reading `*`
before a word as conditional. In `focus` it followed the actual
graph to the triggering state before consulting the matching key.
Generation .98+.05, builds 6.12+.42 and 7.06+.21/23 with the
previous SDK warning. All rows use D from the centering log,
with `p8.6.in` (six variant-1 jobs) open unless indicated.
For the 42 jobs, apply `awk '{for(j=1;j<=7;j++) print $1,j}'`
to that file first. Other jobs are assumed discharged for a
pilot. A sample still ends with exit 1, even when all pass.

|Run|$n$|$k$|passed / tested|CPU / limit|
|:--|--:|--:|--:|:--|
|a|4|6|0/6|47.26+.80/85|
|b|7|10|6/6|21.22+.58/68|
|c|6|8|0/6|47.54+.80/75|
|d|7|9|6/6|18.74+.72/76|
|e|7|0|0/6|47.79+.93/63|
|f|6|9|6/6|18.23+.64/74|
|g|4|9|6/6|17.37+.61/74|
|h|4|9|42/42|37.03+.78/190|
|i|`p8`, unconditional|9|0/6|35.23+.80/86|
|j|4, unconditional|9|0/6|34.11+.70/74|

For i use `LANGUAGE="$w/p8"`. For j strip the `*` from the
file for 4. These controls still tracked the key.
The first deferred point in a corresponds to row 1133776
at rank 5, cell 53 on the first history after `13` from 6.
The reversed y shape is near .267700321868. In the earlier
H0 failure, `scenario.enclose` checked the intervals with y
endpoints 294339616653,294339930026 and x endpoints
851799555029,851799880653 in units of $2^{-40}$
(.88+.05/4). The indicated prefixes were `31213113` and `132311213`.
`python3 -BS "$p/parent.py"` (2.04+.14/14) took sample reversed
tails beginning `13231121331323132` and `312131133` with
repeated `1323`, ratio $887174553121/2^{40}$ and height
$(53+12.003/1024)/208$. Among 83 geometric predecessors
through total length 14, five passed a floating rank filter.
Only one used at most eight digits, lengths 3 and 3, row
786873 at 145 with rank 3. This does not enumerate a proof.
The subsequent test of changed cuts is separate.

## From the samples to all lengths

All scripts here use `python3 -BS`. These computations use small
graphs, independently of the ongoing modified-cut verification.

* Local `rates.py` on the full reachable graph, .71+.04/6.
  First-difference optima to 28 digits on both sides suggested
  the period 4. Comparing candidates for 5 to 21 flank digits
  with all 3-edges (.86+.06/7), and carrying the state sets
  through the first period (.57+.03/6), revealed a possible
  crossing into the fixed connector. A check through inward
  length 20 (1.03+.07/6) showed the effect for lengths 13–15.
  `optima.py` including connector entries through length 26
  took 1.09+.06/6. Explicit routes from 1 and 32 checked at
  lengths 10,13–15,17,21 and the free periodic examples
  (.72+.03/7). The general check `envelope.py` took .94+.04/8.
* Single and multiple cuts on lengths $N=18,\ldots,40$ and
  $60,\ldots,67$ (.16+.03/7). Exhausting small lists up to
  four pairs with first indices near the minimizer, $32\le N<40$
  (.28+.03/6), then comparing neighboring losses (.11+.03/7),
  suggested just two. A full corner calculation from $N=4$ through
  31 (1.30+.04/6) found one or two in each case. `optimal.py`
  checked the infinite continuation (.88+.05/7).
* The ordinary synchronization test at lengths 1 through 10
  (.86+.05/6) showed five digits suffice. First `direct.py`
  expected all reachable vertices to have a successor. It stopped
  at $N=15$ (1.05+.05/9). Trimming dead states to a fixed point
  gave all 29 individual checks (2.92+.03/9). Additional decimal
  enclosures for $N=11,12,13,14,17,21,25,33,39$ took .09+.03/6.
* Reachability, binary probes and periodic checks (.83+.05/8),
  then `counts.py` (.61+.04/8). The first computation is
  exploratory. The proof uses the exhaustive state and eigenvalue
  tests in the second.
* For the inverse problem an exploratory comparison on $11\le N<40$
  took .11+.04/5. Extending two plateaus on $11\le N<32$
  took .11+.03/5. The merged order, including the sum test,
  passed with `merge.py` (.09+.04/5). The first rational
  implementation of `select_guards.py` ran on five targets
  (.09+.03/6). A test of the sign of the quadratic terms first
  passed strings to the matrix routine (.09+.04/5, type error).
  With integers it showed that the conjugate denominators can
  reverse sign (.09+.04/5). We replaced the increasing precision
  test with exact comparison of the three rational coefficients.
  `check_inverse.py` passed 53 algebraic targets, both endpoints
  and a target below the limit (.26+.06/7).
  The commands in [inverse.md](inverse.md) with the numerical
  target and three drops ran in .17+.04 and .13+.02/7.

The [replay commands](README.md#範囲と再現) use the final sources.
Next, one can take a proposed bound, compute the greatest allowed
language for that bound and try it in the full simultaneous cover.
No sampled result above establishes that cover.

Final replay with a 9 CPU second cap per command group passed.
`optimal.py` .60+.02, `merge.py` .09+.02,
`check_inverse.py` .15+.01, `direct.py` 2.47+.02,
`counts.py` .56+.02. All three stored outputs compared byte-for-byte.
[The projection example](../2026-12-29-slabs/example.py) also passed
under Clang with undefined behavior detection, .39+.38/9.
