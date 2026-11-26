# Bounded search results

This draft contains provisional only masks. Exact checkpoints,
frozen input hashes and the final complete iterations are listed
in snapshots.json. Rejected candidate rows or uncleared survivors
do not establish any statement of mathematical impossibility.

- Fresh native seven and eleven each started with all candidates;
  capped at 1800 s. Native source uses the no-reverse rescan fork.
  The complete seven r33 and eleven r19 resume on the optimized
  but otherwise identical arithmetic. Seven shed candidates much
  faster afterwards; only eleven retained a useful chain near the
  bottom of the old verified interval.
- Native seven r26 has 3,225,891 candidates (input to the matched
  comparison; bytes SHA-256
  1d79774ef9c1119815ccb4d647e7ba389da4027f18462dc7f0abc8a4d62fcb11).
  One unchanged step under the ordinary and optimized arithmetic
  retained 3,198,052, removing 27,839, with the same root types.
  The extra menu of 486 pairs retained 3,201,714, removing 24,177
  on this same seed. The row count advantage is not a proof of a
  per-row superset. Do not start another identical all-ones run.
- Nominal lift of the old fixed 313 proof has 26 sides for seven
  and 34 for eleven; it preserves the old exact dyadic side
  coordinate data. Seven eventually lost its useful chain.
  Eleven has the most useful frozen legacy starter for continuation.
- The five-ban arbitrary derivative reference pilot was capped at
  850 s, completing r3 at 766.569 s with 8,615,065 rows. Actual
  types 5 and 6 survived in both orientations. The forward
  physical point component at q was about [−4.624e−19,+3.653e−18]
  from the unclosed r3 donors, the same with or without the
  72 added pair moves. The reflected version was about
  [−4.832e−20,+3.653e−18] under both menus. The unequal-only
  catalogue gives a smaller conditional component. This does
  not invalidate the exact anchor or prove any local gap.
- Bounded quadratic pilot for the seven model, exact marked height
  √20 and root 1221/1332: 9 distinct Q(√5) reduced eventual tails
  found with period length at most 11; 196,193 finite-prefix
  attempts (left extra prefix length at most 9); no matching
  right expansion in the bounded search. An actual witness or
  longer-period possibility is not excluded.

The only best current candidates are the two eleven sets.
For a quick test of physical usefulness, after prepare.sh and
unpacking an advertised mask, run:

    python3 chain.py eleven eleven.mask.bin 2 4.47197
    python3 chain.py lift11 lift11.mask.bin 2 4.47197

Do not regard the resulting band list as certified until a closed
mask passes the independent full C++ audit for every geometry
and the protected physical root and all-position requirements.

Start a new bound on an advertised existing checkpoint, not from
all ones, e.g.:

    V1_WORKERS=4 timeout 1200 ./search-fast eleven.dat result --resume eleven.mask.bin --round-limit 40

Round numbers after resume are local. Separate simultaneous wall
times are not added to obtain effort. No paid compute used.
