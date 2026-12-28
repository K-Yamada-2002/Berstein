# Farey coordinates for small return atlases, exploratory

28 December 2026 JST. Base `6f531db`, pinned upstream
`3d149dc34f94e67fee0bd2a9a51642a9ba8fd537` unchanged.
The tests below were local, single-process, floating probes of
recurrence at lower caps. **No closed table or verified inclusion
resulted.** This log is to avoid repeating the same experiments.

## Conversion

Use $L(x)=x/(1+x)$, $R(x)=1/(2-x)$, $J(x)=1-x$ on the unit
interval. Then $F_d=L^{d-1}RJ$ and $J$ interchanges $L,R$ by
conjugacy. Thus the infinite binary coding starts with runs
$0^{d_1-1}1^{d_2}0^{d_3}\cdots$. In a bilateral binary shift
bound runs by 3, and forbid each excluded digit word as complete
successive runs including a change of color at both ends. For
example `131` gives `1011101` and `0100010`. The past denominator
ratio $D_1/D_0$ becomes $1+D_1/D_0$ or $D_1/(D_0+D_1)$ on appending
$L$ or $R$. In the shape coordinate subtract 1 from the ratio.
On a return to a complement state postcompose the return map
with $J$, retaining the resulting sign of the determinant.

`work/farey/sb.py` formed the suffix automaton, trimmed and
minimized it, then iterated the two hull recursions 54 times.
`return.py` enumerated first returns to each of the following
sections and their color complements. The names of states are
suffix representatives. `one` excludes `131` and `four` excludes
`1312 2131 1313 3131` on the ternary alphabet.

| file | model | representatives | branches |
|---|---|---|---|
| o | one | 00, 010 | 4,4 |
| s | one | 01, 010 | 3,4 |
| ob | one | 00, 01, 010, 0100 | 2 at each |
| f | four | 010, 0110 | 5,6 |

`induce.py` further took a single state and stopped at its first
return, dropping branches reaching a minimum denominator cutoff
before return. For instance `s0i7` uses state 0 of `s` and cutoff
7. These truncated systems are subsets for probing.

## Commands and status

The temporary engines `stack.py`, `center.py` and `edit.py`
adapted the projective samples, polygon clipping and reversible
last return of `work/hinge` to those branches. They produced C++20,
compiled with GCC 14.2 `-O3`. Commands below use local file names.
CPU ceilings were imposed separately using `ulimit -t`. The table
gives the last logged iteration and sampled fraction, including
interrupted runs. Fractions do not measure coverage of a target
interval or constitute an exact test.

Use `MODE=3 SPLIT=1` and `AXIS=5` except as shown.
For the last three runs also use `FIRST=2 CHUNK=2`.

| stack arguments | axis | ceiling, s | last iteration | fraction |
|---|---:|---:|---:|---:|
| `o.sb 36 1.8 256 8 350 .42 co` |6|28|132|.413059|
| `s.sb 36 1.8 256 8 280 .45 cs` |5|17|89|.442125|
| `ob.sb 36 1.8 256 10 280 .45 cob` |5|17|179|.448235|
| `o.sb 56 1.8 640 8 325 .59 co2` |5|17|325|.803889|
| `f.sb 36 1.8 256 7 280 .45 cf` |5|17|112|.881402|
| `s0i7.sb 40 2.2 384 6 190 .58 c1` |3|20|13|.551628|
| `f1i7.sb 40 2.2 384 6 190 .58 c2` |3|20|13|.564876|
| `s0i11.sb 54 2.05 624 6 280 .65 c3` |3|20|19|.699757|

```sh
BY=17 DETAIL=1 WORK=5000 AXIS=5 BULK=2 TRIAL=1 CAP=1500 center o.sb 56 1.8 640 8 1 .5 xxx co2
BY=1 DETAIL=0 WORK=12000 AXIS=5 BULK=1 TRIAL=0 CAP=4000 center f.sb 36 1.8 256 7 12 .5 yf cf
export TRIM=2e-6 FAC=1.035 TRIAL=0 BULK=1 AXIS=5 CAP=2400
WORK=6800 edit o.sb 32 1.82 256 7 38 .5 eo
WORK=5200 edit f.sb 30 1.82 188 7 22 .5 ef
```

The `co2` trial had 27 rows with a failed test and 5 reaching
limits. The `cf` run was interrupted after four rounds (30 s)
with 283 and 233 respectively. The edited tests at 48 and
38 s reached 22 rounds each with 145 and 139 rows still
hitting limits. A one-round `TRIAL=1 DETAIL=1` test at those
two seeds used `BY=13 WORK=100000` (16 s) and
`BY=11 WORK=140000` (15 s) respectively. Counts passing, failing
the test and unresolved at the limit were (9,11,4) and (9,13,0).
No interpretation of a limit as failure is intended.
The use of complement above is a change to the child map itself.
Earlier attempts to identify different bend coordinates merely
by relabeling a twin row were invalid and are not used.

It remains open whether a more economical return with additional
past information can provide strict coverage at these levels.
