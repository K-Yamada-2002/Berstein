# Rechecking only the preimages of new cuts

30 December 2026 UTC. Numerical experiment, base
`0c1b2dbeec1052183eab6021d18a963e68a04bfe`, read-only upstream
`3d149dc34f94e67fee0bd2a9a51642a9ba8fd537`. No certified new
interval. A row with its integer mask and all of its accumulated
cuts describes the portion of the [projective chart](../2026-12-28-projective/cover.md)
we still want to cover. Use the four states `2,3,1,13` for the arms
without `131`. The input masks are only proposals.

## How to propagate a revision

Previously the [rectangle](../2026-12-28-rectangles/README.md) and
[facet](../2026-12-28-facets/README.md) trials restarted row checks.
Here keep a record for each successful piece. It consists of a
source row, its clipped polytope and the linear map on the four
homogeneous coefficients. Index it by every target row of the move.
Use the old clips by the target ratio, curvature and height ranges.
When accepting a move, any parts in old target cuts must be passed
on for other moves, even if the centroid was clear. In the tilted
variant this uses a separate intersection for each old cut. The
list of old cuts is frozen at the beginning of the round. On the
source side also use the new cuts as soon as they are available.

At the end of the round store every new cut together with its row.
In the next round use the index as it was at the end of the last
round. For each new cut and each indexed polytope, intersect that
polytope with the pullback of the cut **within its target row**.
Queue just the nonempty parts for new covers, with the same right
to cut in the source. In particular there is no step requiring
one response good for the full area of some earlier claim.
Historical claims need not be discarded.

The invariant behind this diagnostic would also work in exact
arithmetic. Namely, after an exhaustive initial pass every surviving
point has a witness into the previous set. If the witness stops working,
its image belongs to a newly deleted region in one of its indexed
rows. The next pass deals with that point. Rechecking excess regions
causes no inference of validity in a missing region. With closed
pieces one must specify which facets are retained, or work off a
countable union of boundary preimages, then justify passage to the
limit. Termination with no new cuts would still require an exact
replay, progress, an entry and the noncentral bounds. The code here
uses doubles (`skiperr=2e-12`) and has no such conclusion.

The four-state system admits another cheap operation. For
deterministic live graphs the inclusions of one-sided languages can
be found by starting with all pairs $(i,j)$ and removing one when
some edge of $j$ is unavailable at $i$ or the successor pair was
removed. A removal gives a distinguishing word by induction. Every
path at $j$ is readable at $i$ for a surviving pair, by taking
their transitions together. Here the two full continuations (`2,3`)
each contain both `1` and `13` strictly. In projective coordinates
offer a move to any of these strict subsets even with zero digits,
recomputing the subinterval endpoints. Do not offer a change
only between equivalent charts with zero digits. Consecutive
zero-length operations then have bounded length by strict inclusion.

## Local commands

As in the [seed experiments](../2026-12-28-rectangles/README.md#seeds-and-clipping),
the executable names are local in `work/triggers`. Input SHA-256 for
`one1.in` is `719745b863ef224ebc86fa46ff695397fe20033132ff41af82b9e0502217a361`,
and for `ro` it is `8912e63078dcfae578299522d32f28a0b6fee4e8cf465b5b11129fc47599bf48`.
There are 1,280 rows and the seed occupies 744,767 of their 819,200
height ticks. All limits are per process CPU seconds. Compilation
used GCC 14.2 with the local SDK wrapper, the 13.0/14.0 dynamic library
warning and, from `scored` on, a GCC parameter ABI note.
The shell below shows the template with `opts` an array in zsh.
Unless given otherwise the stride (`BY`) is one, slopes are in
steps of 1/64, the axis depth cap is eight, the total length cap
is nine and the size test is `LEAVES`. Round numbers start at zero.

```sh
h=work/hinge
b=work/triggers
CXX=work/escape/cxx
(ulimit -t 16
 python3 -BS "$b/$gen.py" && "$CXX" -std=c++17 -O3 "$b/$src.cpp" -o "$b/$exe")
(ulimit -t "$cap"
 /usr/bin/time -p env FIRST=2 CHUNK=2 SPLIT=1 "${opts[@]}" \
   "$b/$exe" "$h/one1.in" 40 1.83 640 "$depth" "$rounds" .15 \
   dump work/rectangles/ro > "$b/$name.log")
```

## Integer-tick cuts and then sloping cuts

`build.py` inserts `caps,expire,loop` into `rectangles/bundle.cpp`,
writing `claims.cpp`. Two substitution errors (.01+.01 each) were
fixed before compiling `claims` (1.80+.50/16). The revised `veto`
consults a bitmap of the current deletions at a centroid before
testing it (.01/16 and 1.61+.28/16 to generate and build). Counts
for `try0` below are distinct newly deleted ticks, taken by
differences of live sizes. For the other integer runs use the
bitmap update counts. Equality of counts does not establish
equality of locations. A stop in any row means the rest of that
row and the full check are unknown.

|Name, binary|Extra options|Leaves, depth, rounds|CPU / cap|Completed rounds, new ticks|
|---|---|---|---|---|
|try0, claims|BY=11|170000 9 15|.31+.01 / 9|804 87 2 0|
|vt, veto|BY=11|170000 9 15|.07+.01 / 9|804 87 2 0|
|vt1, veto|—|790000 9 12|2.32+.15 / 12|8019 11114 then storage stop|
|vt2, veto|AXIS=9|815000 15 10|3.57+.12 / 14|7169 9558 then storage stop|
|vt3, veto|BLOCK=2 SUB=2 SCALE=1|700000 9 8|2.42+.11 / 9|14269 21644 then storage stop|

`try0` stored 83,269 records, `vt` 23,775. `vt3` halves both the
ratio and curvature steps. No comparison of its tick counts with
the others without adjusting for the fourfold change of grid.

`fit.py` writes `slopes.cpp` with `capsl,expires,loops` and the earlier
`facets/edges,facets/facets` headers. Use the
[sloping cuts](../2026-12-28-facets/README.md) with `EPS` in
place of .125 and `MARGIN` in place of the cap .5, using the
extra width also for the two-slope case. When the wider-side
hull search to `HIGH=12` (subject to the axis limit) finds
nothing, use the nearest low and high faces displaced by
`EPS/640`. Otherwise use the extreme slopes for spread above
.015 and the narrowest interval's slope for smaller spread.

`slopes` took 1.71+.39/16 to build. `scored` also reads `mass.hpp`
(1.72+.27/16). At $N$ sample positions $j=0,\ldots,N-1$ per row
take the fraction $(j+.5)/N$ across the smaller normalized coefficient
bin and the fractional part of $.5+j(\sqrt 5-1)/2$ across curvature.
Intersect the union of cuts on this line with the initial bands,
measure lengths in diagonal height and aggregate over samples and
rows, including rows left untested. Divide by $N$ times the
original tick count. This is a diagnostic for table erosion.
It does not estimate the size of spectral gaps. $N=17$ unless stated.
In these two early builds the check of the 1,250 rollback count
could truncate a queue without signalling an error. We treat all
results as diagnostic regardless of the observed stack size.
Later builds throw on reaching that cap.

|Name, binary|Extra options|Leaves, rounds|CPU / cap|New strips or cumulative sampled loss after complete rounds|
|---|---|---|---|---|
|st0, slopes|BY=11 EPS=.27|220000 9|.08+.00 / 10|1032 127 1 0|
|st1, slopes|EPS=.18|835000 12|2.67+.31 / 12|11493 17565 then storage stop|
|sc1, scored|EPS=.18|830000 12|2.28+.12 / 12|.0021868638 .0048184114 then storage stop|
|sc2, scored|EPS=.5 SAMPLES=29|875000 12|2.67+.09 / 12|.0049799313 .0115859797 then storage stop|
|sc3, scored|EPS=.063 MARGIN=.18|835000 12|2.50+.13 / 11|.0012091786 then storage stop|

## Language inclusion and deeper moves

`sub.py` inserts `sub.hpp` in the scored version, giving
`subset.cpp` (generation .01+.01, build 1.86+.29/16) with
all the proper language inclusions and the extra limit check.
`dyn.py` then inserts `dyn.hpp` in `subset.cpp`, giving `dyn.cpp`.
After a failed test, try a variable-length descent up to `LONG`,
splitting the wider side at each step according to the centroid
and recalculating Möbius coordinates from the words. Use sets of
three more levels at a time starting from depth eight, stopping
the first time any move is found, with 2,000 recursive visits
per call. The first build `dyn` took .01+.01 and 1.90+.31/16.
`margin` skips a proposal with a cutting constraint of centroid
margin below `8e-12`, and prints the line where an exception was
raised (.01+.01 and 1.98+.16/16). Its source SHA-256 is
`f0f1a15da423d40497d5a1ccdc47dbede367830a11d2811ca2a38b856d491263`.

|Name, binary|Extra options|Leaves, rounds|CPU / cap|New strips or outcome|
|---|---|---|---|---|
|su0, subset|BY=11 EPS=.27 SUBS=1|220000 9|.09+.01 / 10|819 86 1 0|
|su1, subset|EPS=.18|830000 12|3.13+.14 / 13|9161 14361 then storage stop|
|dy1, dyn|BY=11 EPS=.27 LONG=14|220000 9|.16+.01 / 12|750 78 1 0|
|dy2, dyn|BY=11 EPS=.27 LONG=20|290000 9|.01+.00 / 12|stopped on row 11 of round 0, reason unknown|
|ma2, margin|BY=11 EPS=.27 LONG=20|290000 9|.32+.01 / 12|724 75 1 0|
|ma3, margin|BY=11 EPS=.035 MARGIN=.08 LONG=21 HIGH=16 PRINT=1|325000 9|.59+.03 / 12|1357 136 1 0|
|ma4, margin|BY=11 EPS=.001 MARGIN=.001 LONG=21 HIGH=16 SLP=0|325000 9|2.49+.06 / 12|5417 then storage stop|
|ma5, margin|BY=3 EPS=.18 LONG=12|770000 18|.61+.02 / 10|2676 1007 224 63 14 3 0|
|ma6, margin|BY=2 EPS=.18 LONG=12|770000 23|1.56+.04 / 12|4142 2753 1275 575 257 144 95 62 20 13 9 12 9 5 1 0|
|ma7, margin|END=820 EPS=.18 LONG=12|850000 30|2.48+.06 / 12|5293 4013 2366 1225 492 202 74 18 6 1 0|
|ma8, margin|END=875 EPS=.18 LONG=12|905000 35|3.89+.09 / 13|6362 6592 5209 then storage stop|

`ma2` versus `su0` halves neither first-pass cuts (724 versus
819) nor first-pass sampled loss (.0002427172 versus .0002556120),
while storage grew from 22,605 to 46,252. In `ma4` the first
loss is down to .0000945413 for 238,929 records. `su1` versus
`sc1` reduces loss to .0018234882 and then .0040985559.
`ma6`, testing 640 rows, ended with 352,865 claims, `ma7` with
576,569. The partial tests still use **all** rows as possible
destinations. None certifies closure, even on the sampled rows.

An unresolved question is whether most of the records of a
successful move can be discarded by combining adjacent parts
with the same source and target maps, while keeping the extra
region for rechecks small enough. A storage stop is not evidence
against the existence of the interval.
