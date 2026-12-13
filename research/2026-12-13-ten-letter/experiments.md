# Discovery, 2026-12-13

The base is Berstein `845f38ba6f85520a898ef4a2fc9ac82207e848bc`,
[draft #73](https://github.com/K-Yamada-2002/Berstein/pull/73).
The pinned upstream is `3d149dc34f94e67fee0bd2a9a51642a9ba8fd537`.
No upstream edits. [Complete replay](README.md) passed including
the independent fixed-table check, physical entry, all noncentral
bounds and separator audit.

## Optional reconstruction of the proposal

This resolves the [pending ten-digit pair](../2026-12-13-palindrome11/experiments.md).
Use a little-endian host. The local run reused the identical `fern`
graph. Increase the temporary discovery allocation to 140 states.
Replace the old fingerprint in the warm-start script with that of
the eleven-digit proof. Of 132 new side states, 38 reset to full
masks since the old extremal enclosures did not match.

```sh
set -e
src="$PWD/research/2026-11-29-evening-palindrome/src"
base="$PWD/research/2026-12-12-adaptive-bins"
kp="$PWD/research/2026-12-12-keep3"
prev="$PWD/research/2026-12-13-palindrome11"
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
sed 's/38071eb3076031899cfc627e0dd4ed7251c415cb8504c50bcfdf58d45efb7a64/5dba8b63aa847a7e256639b7344b51f409c8f41eeac49b6cc5031b8c3b663384/' \
  "$kp/lift.py" >lift.py
a=1313,3131,21312,31113121,12131113,21113121,12131112,11131213,31213111
b=$a,1111131212,2121311111,31113122,22131113
make_graph fern "$b,21311111312"
make_graph oak "$b,1311111312,2131111131"
python3 -B lift.py "$prev" fern oak oak.seed >oak.lift
python3 -B "$base/cuts.py" oak.json 8 >oak.cuts
(ulimit -t 270; ./search oak.dat oak.bin 1.018 155 8 0 48 .750 oak.seed >oak.s)
(ulimit -t 150; ./search oak.dat oak.fixed 1.018 155 8 0 38 .755 oak.cuts oak.bin >oak.repair)
```

| Mask | Last logged sweep | Stored atoms | SHA-256 of raw bytes |
|---|---:|---:|---|
| Seed | 0 | 153,519,910 | `3450431020ff4a079ef46250dac835c295b56969d6f5225657c31e3a39884631` |
| Floating | 43 | 135,627,208 | `3937961523a5be04f67e2ed893275419dfafdd095a9fc2bfdfc08dec8e022622` |
| Directed repair | 11 | 135,578,343 | `0bbfbbcce06a54c03d325357cb9577a16766298b6cbe4b91ceab2378d639294e` |

The floating discovery process reached its original 210 CPU-second
limit and exited with status 152. It had logged zero changes on
sweep 43 and written 21,605,760 bytes with the logged popcount.
These bytes supplied a seed only. The command above allows more
time. Repair terminated normally. Freeze the final bytes by applying
Python `lzma.compress(data, preset=6)` and `base64.encodebytes`,
then split every 48,000 bytes in lexical order.

A radius-17 enumeration at 4.34652866 found no surviving ordinary
windows. At 4.346528656 the largest candidate suggested the stems
`111113` and `12111312`. An exploratory multi-entry pass on the
initial seed was interrupted while checking a rival after ten
proposed hits. The previous single pair `1222 / 11132` sufficed.
The full verifier used only the repaired table and rechecked the
winning stems, the entry and the comparisons from scratch.

**Next question.** The left stem `111113` and right prefix `12` of
the new maximizer give the centered word `311111312`. Can one
exclude it and its reversal while retaining a closed family?
