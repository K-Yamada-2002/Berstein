# Search and replay, 2026-12-13

Based on Berstein `91bb6e5644c53fab1068479337064499b740801f`
([#71](https://github.com/K-Yamada-2002/Berstein/pull/71)).
Pinned upstream `3d149dc34f94e67fee0bd2a9a51642a9ba8fd537` was
left unchanged. [Fixed replay](README.md#reproduce) completed and
matched [the saved output](verification.json). The search is optional.

## Rediscovery

The previous open question was whether trimming the palindrome
while keeping the rest of the graph parameters could preserve the
fixed point. A floating priority queue on upper heights of legal
windows to radius 28 suggested the two stems. The radius-17 proof
and the separate greedy comparison decide the bound exactly. Trying
the earlier four-digit entries and extending the wider arm up to
four more digits in total recovered the same pair as #71. All 44
intersecting runs before the guard filter were proposals only.

Run on a little-endian host from the repository root. The old input
can be regenerated as below. The local run reused the identical
`mir.dat` and its metadata from #71. The graph hashes are recorded
in each verification report. The first search invocation stopped
at the old 120-state allocation limit before any sweep. The search
below raises this to 124. The fixed checker uses exactly 122.

```sh
set -e
src="$PWD/research/2026-11-29-evening-palindrome/src"
base="$PWD/research/2026-12-12-adaptive-bins"
kp="$PWD/research/2026-12-12-keep3"
old="$PWD/research/2026-12-13-palindrome13"
work=$(mktemp -d)
cd "$work"
make_graph() {
  python3 -B "$src/generate-selective.py" "$1-orig" "$2" --memory 2 --depth 4 \
    --spine 10 --grid 64 --width 155 --pitch 509/500 --shape-steps 12 >"$1.log"
  python3 -B "$src/bands-atomic.py" "$1-orig" "$1-atom"
  python3 -B "$src/add-balanced.py" "$1-atom" "$1" 3/2
}
patch -s -o search.cpp "$base/search.cpp" <"$kp/search.patch"
sed 's/n<=120/n<=124/' search.cpp >more.cpp
c++ -std=c++17 -O3 -I "$src" more.cpp -o more
sed 's/38071eb3076031899cfc627e0dd4ed7251c415cb8504c50bcfdf58d45efb7a64/544b2a4db27844d31c2b4d3125b1f33e75f98703ea6582f81c508c12aa82985d/' \
  "$kp/lift.py" >lift.py
g=1313,3131,21312
a=$g,31113121,12131113,21113121,12131112,11131213,31213111
b=$a,1111131212,2121311111,31113122,22131113
make_graph mir "$b,1213111113121"
make_graph fern "$b,21311111312"
python3 -B lift.py "$old" mir fern fern.seed >fern.lift
python3 -B "$base/cuts.py" fern.json 8 >fern.cuts
(ulimit -t 260; ./more fern.dat fern.bin 1.018 155 8 0 47 .756 fern.seed >fern.s)
(ulimit -t 170; ./more fern.dat fern.fixed 1.018 155 8 0 30 .754 fern.cuts fern.bin >fern.repair)
```

The previous lift reset 32 of the 122 side states whose extremal
tail enclosures changed. The two local runs both reached a sweep
without changes. The guard, entry and closure were verified afresh.
A stale display literal for the upper endpoint in the derived driver
was corrected before registration. The full second replay confirmed
that only this literal changed and now checks it against the entry.

| Mask | Last sweep | Stored rows | SHA-256 of raw bytes |
|---|---:|---:|---|
| Seed | 0 | 129,831,239 | `3825c50b7f6f377ec6341b6e0554b7ca62c77ab386b671e2068f809f12741a79` |
| Floating | 35 | 116,091,151 | `b0958229d8935ee58cf7ba84b14f7fbee1b304363c6c3bae36d9e0036b1e79b5` |
| Directed repair | 10 | 116,050,309 | `5dba8b63aa847a7e256639b7344b51f409c8f41eeac49b6cc5031b8c3b663384` |

**Next question.** The radius-17 floating screen suggests a bound
near 4.34652866 if `21311111312` is replaced by `1311111312`
and its reverse. There is no closure or interval claim for this
pair. Is it possible to keep the less restrictive contexts and
still cut the new maximizer?
