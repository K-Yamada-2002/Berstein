# Search record, 2026-12-13

Base Berstein `936f2c4c713a82acbd2f20afd36f1cee8e0c0ef9`
([#69](https://github.com/K-Yamada-2002/Berstein/pull/69)).
The read-only submodule remains at `3d149dc34f94e67fee0bd2a9a51642a9ba8fd537`.
The [previous question](../2026-12-12-keep3/experiments.md) was how to
remove the extremal center `1111 3 12131111`. Shortening one pair of
bans to length eight works. The graph and all bounds were rebuilt.
Only the search initialization uses the old table.

## Local commands from the repository root

The proof command is `python3 -B research/2026-12-13-eight-letter/verify.py`.
It completed with the [recorded output](verification.json). For the
optional discovery runs use a little-endian host. The verifier decodes
the bitmap bytes explicitly. Each run used one local CPU process.

```sh
set -eu
src="$PWD/research/2026-11-29-evening-palindrome/src"
base="$PWD/research/2026-12-12-adaptive-bins"
parent="$PWD/research/2026-12-12-keep3"
here="$PWD/research/2026-12-13-eight-letter"
work=$(mktemp -d)
cd "$work"
make_graph() {
  python3 -B "$src/generate-selective.py" "$1-orig" "$2" --memory 2 --depth 4 \
    --spine 10 --grid 64 --width "$3" --pitch "$4" --shape-steps 12 >"$1.log"
  python3 -B "$src/bands-atomic.py" "$1-orig" "$1-atom"
  python3 -B "$src/add-balanced.py" "$1-atom" "$1" 3/2
}
patch -s -o search.cpp "$base/search.cpp" <"$parent/search.patch"
c++ -std=c++17 -O3 -I "$src" search.cpp -o search
g=1313,3131,21312,31113121,12131113,21113121,12131112
last=1111131212,2121311111,31113122,22131113
make_graph keep "$g,1111131213,3121311111,$last" 155 509/500
make_graph narrow "$g,11131213,31213111,$last" 155 509/500
sed 's/38071eb3076031899cfc627e0dd4ed7251c415cb8504c50bcfdf58d45efb7a64/019bbbc052bca48c695cae5459cc2eab1f12c43f3063e7587e2dbefcefeafe34/' \
  "$parent/lift.py" >shift.py
python3 -B shift.py "$parent" keep narrow narrow.seed >shift.log
(ulimit -t 240; ./search narrow.dat narrow.bin 1.018 155 8 0 58 .754 narrow.seed >narrow.s)
python3 -B "$base/cuts.py" narrow.json 8 >eight.cuts
(ulimit -t 130; ./search narrow.dat narrow.fixed 1.018 155 8 0 30 .75 eight.cuts narrow.bin >repair.s)
```

The seed maps each new representative to the old suffix, parity and
last two digits. Whenever an extremal tail enclosure changes, reset
every ordered pair involving that state to full. This happened for
74 of the 110 side states. The seed is heuristic. It could discard
otherwise viable solutions, with no effect on the fixed replay.

| Step | Last sweep | Rows | SHA-256 of raw bitmap |
|---|---:|---:|---|
| Seed | 0 | 117,124,372 | `72adc5eae9e2d02aebe2ec1918f91f4690b5b011d569bb91d1d651f6fb1f2b13` |
| Floating search, stable | 33 | 94,019,706 | `fb0a295fa4b01924f31f419ee37f8eef9d6d9d61ba7fbfdfb81654b7a58b1093` |
| Directed repair, stable | 9 | 93,944,882 | `a145fa29ee2930ada095aa4e52a168613f1adff64e62e74998d23104404293af` |

To locate entrances, start from `1121/1321`, `1121/1331`, `1121/1332`,
`1121/1333`, `1121/1322`, `1111/1211`, `1111/1212`, `1111/1213` and
`1112/1211`. Extend the wider available arm, allowing at most seven
additional digits in total. Round physical runs inward, chaining overlaps
from 4.34965 down to 4.3467793644087. All four selected roots passed
the sharp comparison, both finite guards and the direct entrance audit.
The exact input to the proof is [the chain](chain.json).

## Two stronger restrictions left open

```sh
make_graph five 1313,3131,21312,111312,213111 155 509/500
./search five.dat five.bin 1.018 155 8 0 45 .72 >five.s
make_graph seven 1313,3131,21312,1113121,1213111,31113122,22131113 224 253/250
(ulimit -t 170; ./search seven.dat seven.bin 1.012 224 8 0 62 .715 >seven.s)
```

The five-word run stopped at sweep 14 with 8,134,851 rows, the seven-word
run at sweep 28 with 39,329,290. Both reached their early-stop fractions
while cells were still changing. Both are **unknown**. Numerical estimates
of their background bounds, about 4.32602 and 4.34388 respectively, are
screening hints only. The next question is whether the continuation by
2 after `1113121` can be cut in selected contexts while retaining coverage.
The existing table alone gives no answer.
