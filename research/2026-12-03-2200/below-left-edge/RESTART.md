# Restart procedure for the R7 alternate root candidate

Proof remains conditional on a full independent fixed-mask audit, not
anything in these search states.

The scope inputs are the 62-state graph with the seven-letter
palindrome `3121213` replacing W13, the provisional old-mask
projection, and exactly 26 demanded atoms of the separate
`11133 / 12132` physical entry.

Using a restored restart bundle, extract each Zstandard member and
compare its uncompressed digest with the ZIP's manifest. Never resume
with a graph, seed or root list of the same dimensions but different
contents. Recompile the archived search kernel:

```sh
g++ -std=c++17 -O3 -DNDEBUG -pthread search-kernel.cpp -o scope
PREFERENCE_VERIFIED=1 PREFERENCE_LIVE=1 SCOPE_THREADS=4 SCOPE_BATCH=112 \
SCOPE_RESUME=scope.state SCOPE_CHECKPOINT=next.state SCOPE_CHECKPOINT_EVERY=10000 \
./scope candidate.dat seed.bin demand.bin CUMULATIVE_CAP candidate-adopted.bin regular
```

The count is cumulative and includes duplicated history between
two overlapping cache experiments; it is not a unique-cell count.
Return 3 means capped partial search, 1 means some root rows were
discarded by this construction, and 0 means a closed candidate is
ready for the independent fixed-mask replay. Do not use the
`.partial` mask or cached dependencies as proof. For return 0,
re-bind the exact alternate root on the new bitmap, check the
separate radius-16 guard and pads, and independently replay each
geometry and adopted row with the pinned full-family checker.

Scope merging was tried only on checkpoints with the exact same
graph and seed. The merge intersects the active masks, keeps only
cached one-step witnesses whose children survive that intersection,
and visits those needed by the new demanded roots. This is a
search convenience, not a justification to trust serialized
arithmetic or a proof that an excluded row is mathematically
impossible; the independent closure check is still required.

A tight directed-rational entry starts at 4.373476835167, with the
same certified physical overlap and a separate radius-16 all-position
guard. An exact minimization reduces the entry from 26 to 9 demanded
atoms (one geometry, bin −3, atom types 15–23). Nevertheless the
same immutable 310k-equivalent checkpoint yields exactly the same
1,972,371 reachable atoms, 1,713,920 cached witnesses and 258,451
unsettled rows from either entry. This reduction does not accelerate
the present search; keeping the originally pinned demand is fine.
