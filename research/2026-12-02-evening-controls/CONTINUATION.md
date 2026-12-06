# Next exact W13 split checks

No accepted new interval or classical gap is claimed by the scope
statistics. The five physical grafts have been independently bound in
the exact 80-state split, including the extra suffix identity. The
full mask inherits the optimistic #44 atoms; it is not certified under
the extra ban. Only reuse the same hashes:

- candidate.dat: 1167c35b12823060c4d7a7e9612911ec5a8f25ed372f113c13226bc3d5a9c709
- mask.bin: e0491220fa059c84cdeb06a21429de4d2f8ba1e2597bcad7fa8e78c2a6df24c5
- narrow demand.bin: 375bd34349fb3f42faba8f27c291983fef43a75f046aad9c4e86e6b73c9cf36c
- broad-demand.bin: 0ef26b74f1831d091097e5d6a844e7c91541dd41ecbf323be76669f001a4025c

Run restore-w13.sh with absolute PRE and BOOK44, then use
audit-split-physical.mjs with the broad-chain file, the exact bound
4373637185009/1000000000000, upper 4373676789/1000000000 and root
111321/121331. To rebuild the low-memory scope use
make-compact.py with an arbitrary third argument on the earlier
restartable-deps.cpp. Apply make-parallel-scope.py to that output.
Build with g++ -O3 -std=c++17 -pthread. For the reflection variant add
make-reflection-scope.py to the chain before compiling.

The parallel version evaluates a batch on one frozen mask, then commits
proposals in order. If an earlier deletion invalidates a proposal, its
atom is scheduled again. Checkpoints are written only after a whole
batch. Batch size 1 matched the ordinary byte-for-byte checkpoint at
500 exact cells. Larger batches alter the search order and statistics;
they do not alter the final family audit requirement. Ordinary and
reflection checkpoints are not interchangeable.

Starting from a fresh folder, the matched broad runs used
`SCOPE_THREADS=3 SCOPE_BATCH=96` through 120,000 cells, then four workers
with batch size 96. For the reflected narrow control use three workers
and batch size 72. The reflected search checks one representative of
side-swap/ratio inversion. It removes unmatched outer bins and only
retains shared atoms. With pitch p, `[p^k,p^(k+1)]` reflects to
`[p^(-k-1),p^(-k)]`; do not treat reciprocal rounded dyadic endpoints
as identical. The word-pair dictionary is symmetric and normalized
t is unchanged by swapping the arms. A final positive family must
still be re-expanded and independently verified against mathematical
input semantics, strict progress, recursive closure, and Lagrange seams.

Start from the latest verified checkpoint when local replay state is
present and its input hashes match. Otherwise regenerate by replaying
the caps. Use an independently verified final bitmap if any scope
closes; a count of zero reached failures is not acceptance.
