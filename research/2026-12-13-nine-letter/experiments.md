# Two successive shortenings, 2026-12-13

Base Berstein `968baf6410ed6b76d03ff914ccb8cd2d3a0622cb`
([draft #74](https://github.com/K-Yamada-2002/Berstein/pull/74)).
Upstream `3d149dc34f94e67fee0bd2a9a51642a9ba8fd537` stayed read-only.
Both [pine](README.md) and [plum](../2026-12-13-two-periods/README.md)
passed fixed closure, physical entry, guard and recurrence checks.
The complete proof replays use their stored masks and do not need
the search below.

## Optional discovery commands

Use a little-endian machine. The local run reused the preceding oak
graph and the discovery executable with the same source changes.
Each lift copies a mask only when both extremal enclosures match.
There were 32 reset sides in pine and 35 in plum.

```sh
set -e
src="$PWD/research/2026-11-29-evening-palindrome/src"
base="$PWD/research/2026-12-12-adaptive-bins"
kp="$PWD/research/2026-12-12-keep3"
prev="$PWD/research/2026-12-13-ten-letter"
nine="$PWD/research/2026-12-13-nine-letter"
cd "$(mktemp -d)"
make_graph() {
  python3 -B "$src/generate-selective.py" "$1-orig" "$2" --memory 2 --depth 4 \
    --spine 10 --grid 64 --width 155 --pitch 509/500 --shape-steps 12 >"$1.log"
  python3 -B "$src/bands-atomic.py" "$1-orig" "$1-atom"
  python3 -B "$src/add-balanced.py" "$1-atom" "$1" 3/2
}
patch -s -o old.cpp "$base/search.cpp" <"$kp/search.patch"
sed 's/n<=120/n<=140/' old.cpp >search.cpp
c++ -std=c++17 -O3 -I "$src" search.cpp -o search
old=38071eb3076031899cfc627e0dd4ed7251c415cb8504c50bcfdf58d45efb7a64
oak=0bbfbbcce06a54c03d325357cb9577a16766298b6cbe4b91ceab2378d639294e
pine=ae0c758df6bee6d1b8ef70741f9d24739a41a32ec62c393f96bf57ab72d2e203
sed "s/$old/$oak/" "$kp/lift.py" >lift.py
sed "s/$old/$pine/" "$kp/lift.py" >lift9.py
a=1313,3131,21312,31113121,12131113,21113121,12131112,11131213,31213111
b=$a,1111131212,2121311111,31113122,22131113
make_graph oak "$b,1311111312,2131111131"
make_graph pine "$b,311111312,213111113"
python3 -B lift.py "$prev" oak pine pine.seed >pine.lift
python3 -B "$base/cuts.py" pine.json 8 >pine.cuts
(ulimit -t 235; ./search pine.dat pine.bin 1.018 155 8 0 57 .762 pine.seed >pine.s)
(ulimit -t 136; ./search pine.dat pine.fixed 1.018 155 8 0 40 .762 pine.cuts pine.bin >pine.repair)
make_graph plum "$a,31113122,22131113,311111312,213111113,111131212,212131111"
python3 -B lift9.py "$nine" pine plum plum.seed >plum.lift
python3 -B "$base/cuts.py" plum.json 8 >plum.cuts
(ulimit -t 180; ./search plum.dat plum.bin 1.018 155 8 0 51 .762 plum.seed >plum.s)
(ulimit -t 128; ./search plum.dat plum.fixed 1.018 155 8 0 35 .762 plum.cuts plum.bin >plum.repair)
```

| Mask | Final sweep | Atoms | SHA-256 |
|---|---:|---:|---|
| pine.seed | 0 | 137,988,699 | `d124872a4926102a5ba273c63f096ece8c82e46bfd455ddbc49e2b721632db66` |
| pine.bin | 40 | 123,065,135 | `0f5c81aad7d277a0ec1cee357ed5b937292f6257b05ddf2b5d81ec18cef9eda5` |
| pine.fixed | 11 | 123,014,835 | `ae0c758df6bee6d1b8ef70741f9d24739a41a32ec62c393f96bf57ab72d2e203` |
| plum.seed | 0 | 119,042,707 | `31c3606aa70d447e0fcc2be6ad957e50cb80d1f7ed35c332fe8e68497c955a4d` |
| plum.bin | 29 | 104,459,818 | `3f97af056b0a946de652f418a7c3db78a3a4b1962742bdacc8fc30aadf4c111c` |
| plum.fixed | 9 | 104,405,541 | `08c18def1ef79f49e47cd26662069b558d18932b89d3524a99d8c9edd5d04046` |

All four searches ended normally with zero changes. For the stored
proof use `base64.encodebytes(lzma.compress(data, preset=6))` on
each repaired mask and cut the encoded bytes every 48,000 bytes.

## Window and entry selection

The first change answers the [open question from the previous search](../2026-12-13-ten-letter/experiments.md).
Priority search on upper endpoints of ternary cylinder pairs
at depth 20 suggested `1111` and `1212131111`. Radii 17 and 18
did not isolate the ordinary maximizer. Radius 19 did.

For the next change, shortening `1111131212` by one digit
predicted a guard near 4.345787. The more restrictive `11113121`
and its reverse suggested 4.34388 in a depth-20 screen only.
In the chosen graph, starting the greedy proof at radius 8 works.
Longer windows need not leave a single ordered pair up to reversal.
At radius 15, for example, 14 ordered windows survive the comparison.

For plum the old entry has a usable run starting just above
4.345831. An initial short-word scan missed the lower end. A
balanced prefix walk at 4.3457869773442, extending the wider
ternary cylinder up to length 15, proposed `111321 / 12223`.
A local variable collision interrupted the exploratory walk at
the next target. Both runs were then read directly from the
repaired mask and verified independently. [The chain](../2026-12-13-two-periods/chain.json)
uses a rational join at 4.346. The first replay stopped because
the original padding loop required *all* proper prefixes to be
live. The revised driver proves that `21213111` has no possible
next digit and checks every live join. It changes no height cutoff.

**Next question.** Can one use `11113121` and its reverse while
keeping a closed table, or remove only the continuation responsible
for the period `11111213`? The screen alone gives no inclusion
and no exclusion.
