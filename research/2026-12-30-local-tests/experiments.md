# Test log and scope

30 December 2026 UTC. Base `50106dfb898e3ea4895f8a86abd7b3ad1f26f594`,
also using earlier local exploratory files started with
`54963a8bfd7e3f472ae58aefdf2c10865eb380cf`.
Upstream `3d149dc34f94e67fee0bd2a9a51642a9ba8fd537` unchanged.
Small serial tests. Times below use CPU seconds, user plus system,
followed by the cap per command. The scratch probes are listed to
record the tested range. The committed checks supersede them.

## Reproduction from the repository root

```sh
set -o pipefail
d=research/2026-12-30-local-tests
p=research/2026-12-30-overhang
(ulimit -t 8; python3 -BS "$d/look.py" | diff -u "$d/look.json" -)
(ulimit -t 6; python3 -BS "$d/outer.py" | diff -u "$d/outer.json" -)
(ulimit -t 7; python3 -BS "$p/ties.py" | diff -u "$p/ties.json" -)
```

All completed with identical outputs (.52+.01/8, .05+.00/6,
.18+.00/7). These commands verify the finite parts of the proofs.
The limit and dimension arguments are mathematical proposals
requiring review.

## Tests at 4.1

* Used `PYTHONPATH=research/2026-12-28-locks python3 -BS -`,
  `from eight import recover`, with the raw and live graph
  structures rebuilt on each run. The first scratch inspection
  printed the longest dead run convention including one extra
  choice, then failed on a locally unbound variable (.46+.01/8).
  The corrected traversal of all stops from any last live vertex
  measured the exhausted-side length **excluding** the unread
  choice. Maximum 8, counts 641 and 664 (.48+.01/8).
* Tested 8 and 9 by minorizing all continuants by runs of 1s
  (.69+.01/8). One undecided case at 8, vertex 1039. Examined
  the predecessors of 1039, 971, 985 and 1049, one-sided
  projections, delayed stops and extensions at depths 6 and 7
  (.58+.01/9 and .92+.01/9). Trial terminal runs of 1, 2, 12,
  21, 13, 31, 133, 313, 331, 132, 23 and 32 with a second arm
  ending in 2 located the sharp example at 985 (.62+.02/10).
* Refined (1) by testing the endpoints of a reciprocal instead
  of assuming a constant sign on a full cylinder. Used a known
  final 2, then the nonempty suffix bound on the opposite arm,
  then allowed empty prefixes. Six derivative bounds at 8 and
  9, plus depth-8 witness trials with one extra digit from
  `123`, took .46 to .53 user and .00 to .01 system each, caps
  7 or 8. A full pass allowing empty words took .53+.00/8.
* Located the return circuit and checked reverse reachability
  (.46+.01/8, .48+.01/8). Separated the four rejected seeds by
  their earliest unacceptable prefix (.54+.03/8), examined the
  rival lower bounds at common lengths 5 through 14 (.45+.01/6),
  and continued on raw edges until a rival lower bound exceeded
  $4.10001$ (.46+.01/8). This handles even the shortest starting
  words. Incremental runs of `look.py` with the two-arm error
  bound, reverse reachability and short words each succeeded
  (.52 to .55 user and .01 to .02 system, cap 8).

## Outer restrictions and separation

* Temporarily changing the forbidden lists in the earlier
  `ties.isolate` in memory, tried `131,3132,2313`, additions
  of `21322,21323` and their reversals, then the pair
  `3131,1313` in place of `131` with longer words including
  `21312` or `2113112`. The probes used .10+.01, .33+.01 and
  .27+.01, cap 5 each. Rows 1 and 3 were promising. The middle
  row remains unresolved in the enlarged space.
* Checked the contexts ending in `33` (.02+.01/6) and used free
  end intervals for both outer arms with `3131,333132`, their
  reversals, and some larger necessary lists, depth cap 69,
  node stop 900 (.24+.01/6). This isolated rows 1 and 3 with
  just two exclusions. A scratch version of the
  [3132 search](../2026-12-30-3132/experiments.md) starting
  from `1333,2` at cutoff 4.1279, 55 steps and up to 123 digits
  per arm, left a candidate around 4.128002730738
  (.01+.00/6 for preparation, .97+.00/6 for the run).
  It does not prove that optimum.
* The direct bound at 4.128 is enough. Tried thresholds 4.128,
  4.1280017, 4.1280027 and 4.12800273 with depths 7 to 12, 14,
  16 and 19, stopping on a proof. The first suffix-only filter
  was replaced by a full factor test (.03+.01/5, .04+.00/5).
  Four direct cuts and seven digits suffice at 4.128.
  The first outer check swapped coordinates while walking,
  obscuring which ordered prefixes had occurred. Replaced it
  by one preserving both orientations (.04+.01/6 then
  .05+.00/6), and added the pad and inverse pole checks.

The analytic input to [the two-window estimate](windows.md)
is the fixed-block renewal estimate from the earlier slice
proof. See also the [one-sided bound for weighted samples](../2026-12-29-fiber-mass/sampling.md)
with a different measure. Here the test requires a two-sided
approximation in $L^1$ and an exponentially fine grid of terminal
derivative conditions. The next issue is how to secure exact
coverage at **all** targets of an interval. Even the local
statement at almost every marked target permits a nonempty
exceptional set. No interval registry or figure changes.
