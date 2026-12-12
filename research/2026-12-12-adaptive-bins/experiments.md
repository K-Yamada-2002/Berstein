# Discovery and replay log, 2026-12-12

Base Berstein commit `88870cc9570fb14eced40600f8026471eecb5768`,
pinned verify-freiman-constant `3d149dc34f94e67fee0bd2a9a51642a9ba8fd537`.
The [earlier 4.1 trials](https://github.com/K-Yamada-2002/Berstein/pull/65)
motivated changing the bin rule. Their code is outside the proof dependency
chain. The geometry and comparison primitives here come from the
[November 29 sources](../2026-11-29-evening-palindrome/src/).
All runs were bounded local CPU runs.

## Reproduce the fixed table

The full proof command is `python3 -B research/2026-12-12-adaptive-bins/verify.py`
from the repository root. It uses the frozen rows and does not run the search.
For optional rediscovery on a little-endian host, start from the root
and use a fresh temporary directory.

```sh
set -eu
src="$PWD/research/2026-11-29-evening-palindrome/src"
here="$PWD/research/2026-12-12-adaptive-bins"
work=$(mktemp -d)
cd "$work"
make_graph() {
  python3 -B "$src/generate-selective.py" "$1-orig" "$2" --memory 2 --depth 4 \
    --spine "$3" --grid 64 --width "$4" --pitch "$5" --shape-steps "$6" >"$1.log"
  python3 -B "$src/bands-atomic.py" "$1-orig" "$1-atom"
  python3 -B "$src/add-balanced.py" "$1-atom" "$1" 3/2
}
base=1313,3131,21312
make_graph g "$base,31113121,12131113,21113121,12131112" 10 155 509/500 12
c++ -std=c++17 -O3 -I "$src" "$here/search.cpp" -o search
python3 -B "$here/cuts.py" g.json 4 >cuts
./search g.dat candidate.bin 1.018 155 4 0 48 0.77 >search.log
./search g.dat fixed.bin 1.018 155 4 0 24 0.77 cuts candidate.bin >repair.log
c++ -std=c++17 -O3 -I "$src" "$here/verify.cpp" -o check
./check g.dat cuts fixed.bin
```

The search accepts a graph, output, pitch, half-width, number of local
pieces, target skew, sweep cap and early-stop fraction. Two more arguments
enable repair using the power enclosures and a seed file. The search
first samples the moving endpoints at both shape extremes and both
ratio extremes. It tries large products of cylinder widths early.
On failure to cover a target atom with one chain it tries separate
chains for the ratio pieces. Child masks are intersected bin by bin.
The cache only accelerates searching. Rechecking a fixed bitmap removes
the need to trust that cache or the floating-point ordering.

| Run | Stopping event | Stored rows |
| --- | --- | ---: |
| Floating-point discovery | no change, sweep 45 | 25,308,335 |
| Repair with directed endpoint inequalities | no change, sweep 7 | 25,277,370 |
| Fixed checker, independent of the search | all 3,136 geometries passed | 25,277,370 |

After cleanup the search reproduced the frozen file byte for byte on
the local host. The intermediate SHA-256 was
`22f7cde76c7f45d7f480cb836c9c1913dd74c2ad1a6ce5c3e81bc9f3dad5e742`.
The final SHA-256 and proof counts are in [verification.json](verification.json).
Other platforms can choose different witnesses. The fallback traversal
checked all nine pieces missed by the greedy replay on this host.

The physical search extended marked prefixes outward, preferring the
wider side, and joined overlapping projected runs from the upper end
down. Candidate joins were rounded inward and the final
[19 exact bindings](chain.json) were checked again against the diagram,
the frozen rows and the finite guards. The last physical band extends
below the exact guard. Only the part at or above $6\sqrt{646}/35$ is claimed.

## Other bounded probes

For the 4.1 five-word guard use the same shell variables and function as above.

```sh
make_graph five 131,2132,2312,2313,3132 10 140 51/50 10
for skew in 0 .24 -.24; do
  ./search five.dat "five-$skew.bin" 1.018 155 4 "$skew" 15 0.67
done
```

In floating search the chart is set by the command line, overriding
the generated bin grid. For $x=2i/64-1$ the target knots are
$(1+x(1+s(1-x^2)))/2$. At $s=0,0.24,-0.24$ the respective counts were
3,713,684, 3,684,181 and 3,689,069 after five sweeps, below the chosen
stop fraction in all three runs. **All three remain unresolved.**
The proof uses $s=0$ and a graph matching the chosen pitch and width.

The following variants were screened while developing the search.
Each adds the given words to `1313,3131,21312`, including the indicated
reversals. The memory, balanced menu and shape steps match `g`.
The first two used spine 8, pitch 1.02, half-width 140. The last used
the same chart and spine as `g`. Each used 64 uniform targets and four
local pieces.

| Extra bans | Observation | Status |
| --- | --- | --- |
| `3111312,2131113` | A provisional repaired mask had 10,628,067 rows. An independent greedy check missed two pieces. | Superseded, no separate claim |
| `3111312,2131113,2111312,2131112` | At sweep 30 the remaining fraction dropped below 0.67. | Stopped, unknown |
| `1113121,1213111` | At sweep 18 the remaining fraction dropped below 0.77. | Stopped, unknown |

In an earlier pilot the additional bans `13121,12131` and a single
common scalar envelope produced zero rows by sweep 16 (64 targets,
pitch 1.026, 103 negative bins, first 350 moves by width product).
The pilot discarded correlations between moving endpoints. No
mathematical exclusion follows. The final method compares differences
of endpoints on the same box.

**Next question.** Can one remove the extremal period `1213111113`
while retaining closure near the bottom of the new interval?
Targeting a longer subword around its central 3 would leave more
continuations than removing `1113121` globally. The background bound,
entrance and closure would all need new checks. The argument here
does not settle interior at 4.1.
