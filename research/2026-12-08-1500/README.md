# 2026-12-08 | Directed reanchoring and a compact inverse index

Exploration only. No new spectral interval, true gap, component endpoint,
or Lean result is claimed here. The certified lower extent of the
component containing 4.52 remains 4.373473241263 on main (#57).

## Demand-scoped closure

We resumed the added outward word `1213111312` with proposed floor
4.37332839026. The physical entry, all-position bound, and periodic
separator checks match the earlier candidate. Its projected mask is
only a seed; the new child cover conditions have not all been checked.

`scope-packed-index.cpp` is an experimental *finder*, not a checker.
It indexes cached witness parents by child cell (geometry and ratio
bin), not by atom. After a child is removed, it checks the current
witness for exact membership; stale index entries cannot reopen
unrelated rows. Parents are requeued in the same sorted order as full
inverse scans unless the optional scheduling experiment is selected.
The finder also shares move menus for sides with the same
legal/spine flag vector. Actual transitions, derivatives and endpoints
always come from the actual geometry, not its representative.
132 original side states give 66 distinct menu signatures, reducing
the number of menu lists from 17,424 to 4,356, without identifying
any geometric coordinates. The alive bits are packed in RAM; the
checkpoint stream remains unchanged.

At the same 280,016-cell boundary, the full byte by byte checkpoint
(including all witnesses, their order, masks and pending work) matched
for lazy scans, the cell index, and packed alive + shared menus.
The run visited 2,256,303 atoms, rejected 363 and reopened 228 during
the cumulative walk. This tests fidelity on a real instance, not
independent validation of a final certificate. Timing samples were
concurrent, not a controlled benchmark.

An independent stock local test of 212 earlier rejected atoms in 90
cells left 75 failed cells on the original projected seed and 53 on a
reciprocal seed. Both are incomplete. Reusing retained witnesses over
a larger seed is legitimate for candidate search because each local
witness remains supported under addition; stale pending bits for
formerly dead atoms are cleared. The expanded candidate must not
inherit coverage from #56 without checking transfer hypotheses;
the standard fall-back is to replay every selected row independently.

## Separate test: regenerate exact arm anchors

`generate-directed.py` keeps the actual directed restrictions instead
of imposing their reverses. It discards only redundant forbidden words
containing another forbidden word, and adds the intended entry arms to
the shape-envelope seeds. The existing guard and separator arguments
still handle the two outward arms and the central seam; the atlas is
not a substitute for them.

`audit-directed.py` verifies the coordinate table using independent
finite exact-length DFA enumerations. If the longest relevant suffix
length is H, a longer legal word has the same chart key as its H- or
(H+1)-suffix with matching parity. Thus a brute-force alphabet product
at those lengths can be replaced by exact suffix-DFA enumeration
without dropping any chart key.

For the broad cut, the reanchored atlas has 88 sides, 43,781 move
labels and an independently validated physical entry through
the same proposed floor. This reduces potential side pairs by 55.6%
(17,424 to 7,744), but changes both chart anchors and the menu, so is
not a pure performance comparison and does not transfer old proofs.

## Reproduce the prepared broad case

Use a checkout of current main containing the existing verification
assets and overlay this draft directory under `research/`.
`bash prepare-broad.sh /tmp/berstein-broad-new` reconstructs the pinned
#56 data and this candidate (fresh directory; NumPy, Node, and a C++
compiler needed). The rational guard floors are exact. Compile
`g++ -O3 -std=c++20 -DNDEBUG -pthread scope-packed-index.cpp -o scope`.
In the new `broad/` directory set `PREFERENCE_LIVE=1`,
`PREFERENCE_VERIFIED=1`, `PREFER_ATOMS=$PWD/prefer-unchanged.bin`,
`SCOPE_BATCH=48`, `SCOPE_THREADS=4`, `SCOPE_LAZY_INVERSE=1` and
`SCOPE_CELL_INVERSE=1`; run
`scope candidate.dat projected.bin demand.bin BUDGET output.bin regular`.
Use an absolute `SCOPE_CHECKPOINT` path with `SCOPE_CHECKPOINT_ZSTD=1`
and load with `SCOPE_RESUME` plus `SCOPE_RESUME_ZSTD=1` if continuing.
Exit 3 is unresolved, exit 1 reports a removed demand, and even exit 0
requires fresh independent selected-row replay plus the analytic and
physical gates. No status short of those gates changes the result registry.
