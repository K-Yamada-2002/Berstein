# Search record, 2026-12-13

Base Berstein `fa10e3d960346d0e9d873f8728591b9a36f85b2d`
([#70](https://github.com/K-Yamada-2002/Berstein/pull/70)).
Upstream `3d149dc34f94e67fee0bd2a9a51642a9ba8fd537` remains unchanged.
The [full replay](README.md#reproduce) finished and produced
[verification.json](verification.json). It reads the fixed rows and
uses no search executable.

## Optional rediscovery

The runs used a bounded local process for each search. On a
little-endian host start from the repository root. The [seed routine](../2026-12-12-keep3/lift.py)
uses the new representative's longest old suffix, last two digits
and parity. If either extremal tail enclosure has changed, reset
that side to full. The input mask is the [previous fixed table](../2026-12-13-eight-letter/verification.json).
Here 34 of the 120 side states were reset. This is a heuristic.

```sh
src="$PWD/research/2026-11-29-evening-palindrome/src"
base="$PWD/research/2026-12-12-adaptive-bins"
kp="$PWD/research/2026-12-12-keep3"
old="$PWD/research/2026-12-13-eight-letter"
here="$PWD/research/2026-12-13-palindrome13"
work=$(mktemp -d)
cd "$work"
make_graph() {
  python3 -B "$src/generate-selective.py" "$1-orig" "$2" --memory "$3" --depth 4 \
    --spine 10 --grid "$4" --width 155 --pitch 509/500 --shape-steps 12 >"$1.log"
  python3 -B "$5" "$1-orig" "$1-atom"
  python3 -B "$src/add-balanced.py" "$1-atom" "$1" 3/2
}
patch -s -o search.cpp "$base/search.cpp" <"$kp/search.patch"
c++ -std=c++17 -O3 -I "$src" search.cpp -o search
sed 's/38071eb3076031899cfc627e0dd4ed7251c415cb8504c50bcfdf58d45efb7a64/a145fa29ee2930ada095aa4e52a168613f1adff64e62e74998d23104404293af/' \
  "$kp/lift.py" >lift.py
g=1313,3131,21312
a=$g,31113121,12131113,21113121,12131112,11131213,31213111
b=$a,1111131212,2121311111,31113122,22131113
make_graph narrow "$b" 2 64 "$src/bands-atomic.py"
make_graph mir "$b,1213111113121" 2 64 "$src/bands-atomic.py"
python3 -B lift.py "$old" narrow mir mir.seed >lift.log
(ulimit -t 260; ./search mir.dat mir.bin 1.018 155 8 0 46 .758 mir.seed >mir.s)
python3 -B "$base/cuts.py" mir.json 8 >mir.cuts
(ulimit -t 190; ./search mir.dat mir.fixed 1.018 155 8 0 36 .754 mir.cuts mir.bin >mir.repair)
```

| Mask | Last sweep | Stored rows | SHA-256 of raw bytes |
|---|---:|---:|---|
| Seed | 0 | 126,390,231 | `3167e07128b5ecbe9a4b7e056e70ff63b42ed13962c540564a1bb1b65219df6d` |
| Floating, stable | 30 | 111,967,529 | `48e1a8c3e584dab71d9404bd1a5ae66adda76a0266e427f8fa7cb4140bfc7b5b` |
| Directed repair, stable | 10 | 111,928,561 | `544b2a4db27844d31c2b4d3125b1f33e75f98703ea6582f81c508c12aa82985d` |

To search for an entrance, start with all unordered pairs of legal
four-digit prefixes. Discard pairs whose simple ternary hull misses
the target. Try each extension of the wider hull, giving priority to
an arm whose shape is outside its state enclosure, up to four more
digits in total. Try consecutive runs in the actual bin and reject
any failing the marked guard. The [selected entry](chain.json) is
checked directly in the proof, without trusting this optimization.

## Other bounded experiments

All six cases below remain **unknown**. The last printed sweep
in each still changed cells. A time limit or a stopping fraction
does not show that a graph has no closed table. The pilots retained
ratio pitch 1.018, half-width 155, eight local subdivisions and
uniform target spacing.

| Run | Side states | Target atoms | Last sweep | Stored rows | Reason for stopping |
|---|---:|---:|---:|---:|---|
| maple | 62 | 64 | 17 | 27,432,101 | CPU limit |
| scarlet | 50 | 128 | 19 | 38,481,830 | Fraction |
| ruby | 74 | 128 | 23 | 86,424,186 | Fraction |
| plum | 62 | 128 | 28 | 59,219,752 | CPU limit |
| dawn | 96 | 64 | 24 | 69,028,315 | Fraction |
| aurora | 96 | 128 | 24 | 142,576,633 | CPU limit |

The two trials with three remembered digits are maple and ruby.
The scarlet and ruby languages leave `1113123` available, with a
screening value near 4.338753. The plum language removes `1113122`
only after a 3, with screening value 4.343880. Dawn and aurora
shorten just the pair `1111131212` and its reversal from #70,
with screening value 4.346273. These are background estimates.
They supply no additional inclusion.

For the 128-atom tests the [pilot search patch](pilots/search128.patch)
is applied to the patched #69 search. The corresponding [experimental
checker patch](pilots/verify128.patch) was compiled only. There was
no verified 128-atom mask. The 64-atom interval proof uses neither
patch. To repeat a pilot individually, reuse the setup above and
the relevant lines below. A machine-dependent CPU timeout may stop
at a different sweep.

```sh
sed 's/len(K)<=65/len(K)<=129/' "$src/bands-atomic.py" >atoms.py
patch -s -o s128.cpp search.cpp <"$here/pilots/search128.patch"
patch -s -o v128.cpp "$base/verify.cpp" <"$here/pilots/verify128.patch"
c++ -std=c++17 -O3 -I "$src" s128.cpp -o s128
c++ -std=c++17 -O3 -I "$src" v128.cpp -o v128
e=$g,1113121,1213111,1113122,2213111
f=$a,111113121,121311111,31113122,22131113
make_graph maple "$g,111312,213111" 3 64 "$src/bands-atomic.py"
(ulimit -t 120; ./search maple.dat maple.bin 1.018 155 8 0 55 .711 >maple.s)
make_graph scarlet "$e" 2 128 atoms.py
(ulimit -t 135; ./s128 scarlet.dat scarlet.bin 1.018 155 8 0 62 .776 >scarlet.s)
make_graph ruby "$e" 3 128 atoms.py
(ulimit -t 245; ./s128 ruby.dat ruby.bin 1.018 155 8 0 58 .799 >ruby.s)
make_graph plum "$g,1113121,1213111,31113122,22131113" 2 128 atoms.py
(ulimit -t 235; ./s128 plum.dat plum.bin 1.018 155 8 0 60 .77 >plum.s)
make_graph dawn "$f" 2 64 "$src/bands-atomic.py"
python3 -B lift.py "$old" narrow dawn dawn.seed
(ulimit -t 225; ./search dawn.dat dawn.bin 1.018 155 8 0 48 .757 dawn.seed >dawn.s)
make_graph aurora "$f" 2 128 atoms.py
python3 -B "$here/pilots/double.py" dawn.bin aurora.seed
(ulimit -t 300; ./s128 aurora.dat aurora.bin 1.018 155 8 0 64 .77 aurora.seed >aurora.s)
```

The last seed doubles every coarse bit and expands each resulting run
by one fine atom at either end. Its SHA-256 is
`b16a2acc1a43143b7e59608ce13e384dc73d812506dce24f1961733ea5cd306a`.

**Next question.** Can the shorter palindrome `21311111312`
preserve closure? Its estimated ceiling is about 4.34670851.
It would exclude the present maximizing configuration but requires
a fresh graph, closure, entry, guards and joins.
