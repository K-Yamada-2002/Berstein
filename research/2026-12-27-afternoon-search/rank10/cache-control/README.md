# Parent-needs cache comparison (not adopted)

Cache the exact parent needed band per (row, rank) in the old steer verifier.
It is independent of the incoming flag/hand as long as table, rank and
zero-count deletions are fixed. Apply need-cache.patch to the pinned main
source, compile the same partial local driver with and without the change
with -std=c++20 -O3 -DNDEBUG. Run the same full flag input and [70000,70512)
range, one worker. Both receipts are byte-identical on 512 starting flags
and 1,349,840 boxes. Under concurrent research load, elapsed/user/sys
seconds were 41.157/26.190/5.112 without cache and 61.339/35.133/8.185
with cache. No successful acceleration in this test; do not change the
ongoing hash-pinned verifier.
