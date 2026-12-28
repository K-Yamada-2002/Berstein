# Weighted progress, shared histories and longer projective returns

28 December 2026 JST. Base `d74f18d939a38edcf6bb8acdbcd5ff907ddc9152`.
Exploratory floating-point tests for a proof towards the low end
of Berstein's interval, following the [previous projective
runs](../2026-12-28-rewrite/). None of these tests certifies an
inclusion or an obstruction. In particular a marked cell, or a
cell for which a local computation hit a limit, has no mathematical
exclusion meaning. No change to the pinned source or public figure.

## Setup

Temporary generators in `work/clock` modified local versions of
`work/hinge/slideg.cpp` and `stack.cpp`. Build command
`sh work/clock/build NAME` generated a C++20 source and compiled
with GCC 14.2 `-O3`. Inputs used
[Chart](../2026-12-20-width/chart.py), memory 1, no grouping, bans
`131` for `one1` and `131 2132 2312 2313 3132` for `low1`. No
identification by future language was used on these runs.

Local command pattern, with overrides as stated below:
```sh
h=work/hinge
c=work/clock
export TWIN=0 REAL=1 AXIS=8 SPLIT=1 PAD=1e-10 TRIM=2e-6 FAC=1.035
export TRIAL=1 BY=53 BULK=1 WORK=40000 CAP=4600 SHORT=3 RECALL=2 MORE=7
"$c/weigh" "$h/one1.in" 54 1.9 1024 8 1 .5 "$c/LABEL" "$h/pt6"
```

The three 2-digit fields of `EQUAL` are positive additive weights
on digits 1,2,3. A rewrite may lose up to `SHORT` digits subject
to progress in this weight, using up to `RECALL` old digits per
side and new total length up to twice that depth plus `MORE`.
`group` initially shares a literal suffix among all possible
predecessors. It requires the move to be legal for all these
origins, with a single synchronized landing. On failure it can
separate histories. `EXD=1` delays even the final separation.
For `skew`, with row equation $PX+QY+GXY=Z$ and $P+Q=1$, try
cuts obtained at $Y=X+d$, $X=t-q_0d$, with $q_0$ the bin midpoint,
$d=2k/(\mathrm{NT}-1)$, or just $d=0$ for `NT=1`.
`long` extends the on-line walk after the precomputed depth by
composing maps $A+aX/(1+cX)$.

## Logs of completed and capped probes

* `t0`–`t4`, `weigh`, `BY=73 RECALL=3`, weights
  303030,344961,244460,281622,294044. The first used `SHORT=0`.
  Mark counts 119,140,139,146,106 and limit counts 8,8,8,6,9.
* `d0`–`d2`, `BY=97 WORK=70000 PAD=0 EQUAL=313232`,
  `SHORT/RECALL=1/2,2/3,3/4`. Marks 64,53,14 and limits 1,1,5.
  `g0`–`g3` used `group` with its default weights, `SHORT=3`,
  same sampling and work, `RECALL=2,3,3,4`, last two with
  `EXD=1`. Marks 51,55,55,45 and limits 1,0,0,2.
* `ng` used `one1 36 1.82 400 7 22 .5`, `group`, `BY=1 TRIAL=0
  EXD=1 RECALL=2 AXIS=7 MORE=5 EQUAL=313233 WORK=3200 CAP=1900`.
  After 22 rounds there were still 61 changes and 468 limits in
  the last round. `ngs,ngss,ngsss` rechecked one round, `BY=91
  WORK=120000` with recall 2,3,3, last with `BULK=0`. Marks
  68,65,65, no limits.
* `gauge` measured removed width on two families of initial
  bands. `GOAL=0` uses $[L,1-R]$. `GOAL=1` uses the largest
  adjacent gap $(a,b)$ and $[a(1-2L),b+2R(1-b)]$ with a
  centered fallback for small gaps. An early version comparing
  nonadjacent branches was discarded. Trials of symmetric
  .08,.15,.25,.32 used `25 1.85 100000 10`, `AXIS=7`. The gap
  probe also tried `31 1.22/.95/.84 100000 12` with .02,.12,.19,.30
  and `AXIS=8`. With the corrected gap, `40 .98 1000000 14`,
  `AXIS=9`, .155, no tilt, the two models missed about .000679
  and .002801 of sampled width. A large loss came from equal
  signs on the pair of states labelled 13.
* `GOAL=0` tested `40 1.04 1000000 15`, $L=.32,.4,.465,.5,.53$,
  $R=.07,.21,.29$. With either label 13 dropped, trials used
  `40 1.05/.88/.72 1000000 14` at $.38/.19,.4/.21$, and
  `40 1.14 1000000 17` at $L=.394,.42,.435,.467$ and
  $R=.235,.28,.33$. At `40 1.05 1000000 17` and $.38/.19$
  the missed fraction was still about .0000371156.
* `inner` was made with `40 1.05 400` dropping either label 13
  and retaining $[.38,.81]$. At `one1 40 1.05 400 10 1 .5` from
  this seed, `gi1,gi2,gi3` used `group BY=31 EQUAL=303132
  WORK=17000 MORE=9 BULK=0`, recall 1,2,3, the latter with `EXD=1`.
  All had 15 of 24 failing rows. `ns1,ns9,ns17` used `skew` with
  those `NT` values, recall 2, `TRIAL=0 WORK=19000`, with 94,95,93
  new cuts and one limit each.
* Isolating row 496 by `START=496 END=497 BY=1 WORK=150000`,
  `d496,d496b` with recall 2,3, latter `EXD=1 AXIS=9 MORE=10`,
  gave 17 misses each. `python3 -BS work/clock/find.py d496b.log 40`
  failed to find immediate depth-10 returns from those fixed
  prefixes. Direct physical candidates existed at depth 20.
  The `long` probes `len0,len1,len2` used `AXIS=6 RECALL=2
  MORE=9 BULK=0 WORK=72000` with `LAST=0,5,9`. They marked
  17,5,0 with limit counts 0,1,1. Thus **zero marks did not
  close the last probe**.
* `p56,p56h` on `one1 56 1.86 640 10 1 .5` from `c56`,
  `BY=89 EQUAL=303132 WORK=30000 MORE=8 AXIS=6 BULK=0` with
  recall 2 and 3, `EXD=1` and last `LAST=1` marked 34,30 with
  no caps. A 14-round `l56` trial at `BY=1 TRIAL=0 AXIS=5
  RECALL=2 EXD=1 WORK=14500 CAP=1550` was interrupted after
  about 86 seconds. The first two rounds marked 6186 and 7951,
  with 59 and 200 caps.

A useful next question is whether conditioning on previously
excluded **pairs** of directions can save a union of selected
projected images at 4.1. [The product obstruction](../2026-12-28-presentation/pairs.md)
concerns only a construction retaining both pieces at every
opening. It leaves conditional coverings available.
