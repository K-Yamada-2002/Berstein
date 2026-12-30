# Discovery and checks

30 December 2026 UTC on `codex/berstein-20261228` based on
`738925a39bd8aae2d14c812e3ee0191dff485cc6` with the two scripts
in this directory. No changes in `upstream`, pinned at
`3d149dc34f94e67fee0bd2a9a51642a9ba8fd537`. The separate ongoing
landing and height experiments do not enter these checks.
CPU times below are user + system in seconds / per-process limit.

* The input tables from [the strict cover](../2026-12-28-projective/README.md)
  have SHA-256 `73d7efaa60dcca76590b39e44d7dd9d126215d2954d895048da5b7527871fd99`
  (`ordinary.json`) and `65859ebd9f5026d42a6012d9205adc6bb2f7d7565fad91f3b3cc7c02225719d0`
  (`ordinary.txt`). Use the earlier two full verifications for
  closure. The [eleven-rule proof](../2026-12-29-reserved/README.md)
  is separately needed only for the tighter non-effective-threshold bound.
* Preliminary `quad.py` (.54+.02/8) used the proposals in
  [entries.py](entries.py) in three stages. For $1\le n\le90000$
  try (2) and the two neighboring choices $a\pm1$ with unchanged
  trace. For the 490 misses (largest 3,603), with $m=\lfloor\sqrt n\rfloor$
  take $\max(1,\lfloor m/2\rfloor)\le a\le 2m+1$,
  $d=\lfloor n/a\rfloor+k>0$, $-2\le k\le3$ at $i=j=3$.
  For the remaining 60 (largest 660) use the latter ranges and
  all 100 ordered state pairs. No misses. A corner probe at
  $(a,d)=(500-e,500+e)$, $e=0,30$, $b=\pm30$, $c=0,2$
  gave row 815 in one of the two orders at each vertex
  (.01+.01/5). Membership at corners in a union of rows alone
  would not suffice, hence the common linear inequalities.

```sh
d=research/2026-12-30-two-lattices
o=work/two-lattices
mkdir -p "$o"
(ulimit -t 10; /usr/bin/time -p python3 -BS "$d/entries.py" >"$o/list")
(ulimit -t 17; /usr/bin/time -p python3 -BS "$d/replay.py" "$o/list" >"$o/report")
diff -u "$d/verification.json" "$o/report"
```

* Full generation .66+.02/10. Independent rational replay
  4.73+.03/17 including the eight corners, all 90,000 lines
  accepted. The output is [verification.json](verification.json).
  As a diagnostic change $ad-n$ to $ad-n+1$ at the first entry.
  Both orders fail the replay band test (.02+.01/7).
* No computation for [the exceptional set](exceptional.md) or
  [orbit equivalence](orbits.md). The smaller alphabets still
  lack either an open set or a category argument proving (H).
  A next question is whether one can force a simultaneous
  contact on every irrational orbit at cp35, or prove a stronger
  uniform bound for the rational classes.
