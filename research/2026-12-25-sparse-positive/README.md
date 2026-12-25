# Sparse high-resolution band certificate: known Hall positive control
2026-12-25 JST, Berstein main 688bf3a709898625e204203ef38fb0f0be33118f.
An exact validation of the sparse ratio-sliced interval search format,
**not a new spectrum result**.

Represent each state/ratio row by a sorted list of disjoint integer
endpoint runs [a,b] on a fine height grid Z. Never allocate Z bits per
row. For each allowed move pair, compute the union of ratio-sliced
parent images of current child runs; across adaptive parent parameter
boxes intersect child-box coverage, then unite with whole-box
coverage. Intersect with the previous parent band and round inward to
integer endpoints, optionally discarding short intervals or keeping
only the largest fixed number of components. These are search
heuristics and cannot be invoked as proof of absence.

At a floating fixed point emit selected per-row donor records; the
independent exact Fraction checker reads the sparse runs, checks
every exact child row-specific z run, coupled width and inverse-q
bounds, adaptive box split, rational parent images, and coverage
of every retained band. No float output is trusted as a theorem.

Known C4 Cantor sum positive control: 16 states/Q16/Z65536, 32-run
cap, minimum run4 grid units. Two discovery rounds reach fixed
point with total width536,854,528 height-grid units represented by
just8192 interval runs (all8192 rows, mirrors included). Sparse
mask is81KB rather than a dense512MB mask. Exact replay passes
15,361 donors and4096 boxes in ~15s CPU. This is a known C4 sum
test, not an interval in Berstein's target. No lower-window closure
is claimed in this package.

Replay:
    xz -dc hall-sparse.proof.xz > /tmp/hall-sparse.proof
    python3 -B -c 'import multi_exact_sparse as m;m.verify("hall-k2-m2.graph","hall-sparse.sparse","/tmp/hall-sparse.proof",[])' | cmp - hall-sparse.exact.json
Discovery:
    g++ -O3 -std=c++17 source/macro_sparse.cpp -o /tmp/macro-sparse
    /tmp/macro-sparse hall-k2-m2.graph 16 65536 .15 30 /tmp/hall-sparse 2 4 7 32 4
