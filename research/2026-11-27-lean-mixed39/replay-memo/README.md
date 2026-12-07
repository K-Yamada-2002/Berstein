# Memoized Lean successor replay (pilot)

`MemoReplay.checkGeometryCached_eq` is a kernel theorem that the
memoized checker returns exactly the same Boolean as the existing
`SparseGrouped.checkGeometry`, for every input, mask, geometry and witness
list. It does not require that the memo key proposer be complete: missing
keys fall back to the original exact rational comparison. Cache entries
are computed from the same normalized side and the same endpoints, not
loaded from C++. The theorem uses only the standard `propext`,
`Classical.choice`, and `Quot.sound` axioms.

On the frozen #39 graph, geometry range [288,292), both runners accepted
1,124 cells and 28,501 adopted rows from identical witnesses. Checker
elapsed time was 14.104 / 16.087 seconds without the memo, 5.145 / 6.154
seconds with it. These elapsed samples exclude graph import, Lean
startup and witness export and do not establish a speedup for a whole table.

Compile `MemoReplay.lean` against the pinned #40 environment. Add the
directory containing its olean to `LEAN_PATH`. For a same-input run:

```sh
lean --run MemoBench.lean GRAPH MASK TAPE_DIR 288 292 old
lean --run MemoBench.lean GRAPH MASK TAPE_DIR 288 292 memo
```

`MemoReplayMain.lean` uses only the memoized checker and has the same five
range arguments as the standard compiled replay. It labels its receipt
`memo=true`. The current proof has the same trust boundary as the old
runtime replay. No entire adopted table is kernel-reduced here.

The exporter optimization is separate and untrusted. It performs a
cheap **one-sided negative prefilter** on normalized, anchored endpoint
boxes, falling back to the previous comparator otherwise. On six actual
#46 geometries it produced byte-identical witness files for 41,499
adopted rows, with elapsed exporter time 46.510 → 22.329 seconds.
The memoized Lean checker independently accepted all 6,831 selected
rows in actual #46 geometry 1352 and rejected erasure of a necessary
child from another geometry. Both accelerations were also exercised
together on actual #53 geometry 6307 and #39 geometry 288.

To prepare the two optional acceleration artifacts, run
`bash prepare-memo.sh BUILD_DIR` with the same `R7_WORKDIR` and
`LEAN_PROJECT_ROOT` as the other scripts. Pass the prepared directory
as `MEMO_BUILD_DIR` to the later whole-table replay wrappers. Leave it
unset to replay with the original runner. The change in timings is
specific to the measured scopes; neither acceleration weakens the
acceptance conditions or makes the whole-table run a kernel reduction.


`MemoStream.lean` loads the immutable graph and adopted bitmap once per
process, then accepts input lines `LO HI TAPE_DIR` with half-open geometry
ranges; send `quit` to close it. It calls the same proven memoized checker
and can be run with
`lean --run MemoStream.lean GRAPH MASK` in the prepared environment.
A caller must verify that every disjoint scope, tape and expected row
count is accounted for; process readiness alone is not acceptance.
