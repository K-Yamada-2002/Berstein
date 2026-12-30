# Sharing ancestor planes during discovery

30 December 2026 UTC. Based on
`08bc3a96c0b02f6d45ea7dcf46873288b7b1adad` with read-only upstream
`3d149dc34f94e67fee0bd2a9a51642a9ba8fd537` unchanged. These are
local, floating-point diagnostics only. No closure or new inclusion.

## Representation

Use the [rechecks of new cuts](../2026-12-30-triggers/README.md)
on the four-state language omitting `131`. A successful fragment
on a source band is obtained by clipping its initial hexahedron
a finite number of times. Store the unsigned plane equation once
per split and a **signed** link to the preceding split, using the
sign to specify which half to retain. Link zero denotes the
original band. Keep temporary links during one attempt and
copy only the ancestors of successful claims to permanent storage.
A claim then needs a row, a band index, a signed link, two
indices of the Möbius coordinate changes (the two one-arm
changes are interned separately), and an outer height bound.
Here the bound is a pair of floats after adding `1e-7` outwards
at both ends in doubles.

Regenerate the vertices only if the height test passes. Follow
the links backwards to collect a list, apply the same split
operations in the original order, then intersect with the
pullback of the new cut as before. In exact arithmetic this
reconstructs the polyhedron by induction on the list length,
including for a negative link where one keeps the rejected
piece. The transfer matrix is obtained by substitution from
the two coordinate changes. A single split between two active
regions still uses just one additional plane, regardless of
their numbers of vertices. Repeated clipping can cost more CPU
time than carrying the list of vertices. No rounding or clipping
in the implementation here is intended for a verifier.

## Tests

Local disposable `work/glue/thin.py` modifies `work/triggers/dyn.cpp`
(SHA-256 `f0f1a15da423d40497d5a1ccdc47dbede367830a11d2811ca2a38b856d491263`)
as above to produce `thin.cpp`
(`73015925af07f080ca5b6ad495ab4b50da4e28ad9d4b8f70d22a81a00336ff5d`).
The inputs and defaults are the [prior ones](../2026-12-30-triggers/README.md#local-commands).
Generator and GCC 14.2 compilation took .01+.00 and 2.19+.40 CPU
seconds with a 16 s limit, the same ABI note and library warning.
The zsh commands use the options in the table.

```sh
b=work/glue
(ulimit -t 16
 python3 -BS "$b/thin.py" && work/escape/cxx -std=c++17 -O3 "$b/thin.cpp" -o "$b/thin")
(ulimit -t "$cap"
 /usr/bin/time -p env FIRST=2 CHUNK=2 SPLIT=1 LEAVES="$leaves" "${opts[@]}" \
   "$b/thin" work/hinge/one1.in 40 1.83 640 9 "$rounds" .15 dump work/rectangles/ro > "$b/$name.log")
```

|Name|Extra options|Leaves, rounds|CPU / cap|New cuts in each **complete** round|
|---|---|---|---|---|
|th0|BY=2 EPS=.18 LONG=12|770000 23|1.98+.02 / 12|4142 2753 1275 575 257 144 95 62 20 13 9 12 9 5 1 0|
|th1|EPS=.18 LONG=12|3000000 30|22.71+.59 / 24|8370 12734 15037|
|th2|EPS=.18 LONG=18 HIGH=16 PRINT=1|2050000 2|9.01+.24 / 19|7583|
|th3|EPS=.065 MARGIN=.085 HIGH=9 SLP=0 LONG=12|2200000 10|15.83+.14 / 18|13512 22140|

For `th0` only, `time -lp` printed the timing, then failed to read
`kern.clockrate` after the child reported completion. Removing the
new fields from `joins` to just before `stack` and the suffix
from `checks` on, each log from `ma6` and `th0` has SHA-256
`191e64b1067a2b081c73b7df02a7000022848dc52f1cecba7defaad8ab4fb8e5`.
This compares counts and the sampled losses on the 640-row test,
without comparing individual moves. The 352,865 claims have
510,289 split planes and 11,791 distinct legs, replacing the
lists of 2,731,446 vertices and 352,865 complete maps.

The full 1,280-row checks are **incomplete**. `th1` stopped at the
storage cap during recheck 11,827 of round 3 (round 0 is initial).
`th2` hit the local work budget of 250,000 during recheck 3,963 of
round 1. `th3` stopped at the storage cap during recheck 20,464 of
round 2. For `th1` and `th3` after two complete rounds the 17-sample
loss fractions of the original mask were .0040657346 and .0016002461.
The latter changes both the width and the slope selection. It needs
more claims and cuts even at this point. These numbers say nothing
about the size of a gap in the spectrum. Can one choose the target
moves with enough clearance from later deletions that the numbers
of new cuts decrease on the **full** chart?
