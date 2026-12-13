# Discovery record, 2026-12-13

Base Berstein `4f39a450794141de61783616ee16e940d7f791bb`
([draft #75](https://github.com/K-Yamada-2002/Berstein/pull/75)).
Upstream `3d149dc34f94e67fee0bd2a9a51642a9ba8fd537` stayed read-only.
The [fixed proof](README.md) passed. The discovery searches below
are optional and use floating point.

## Reconstructing the candidate

On a little-endian machine reuse the previous graph (plum) and
extend the bans by one reversed pair (bay). The lift resets 42
sides. The original run requested 50 sweeps with a CPU limit of
210 seconds. It stopped with status 152 after logging sweep 28
(130,643,328 atoms, 11,066 changes). The last complete checkpoint
was at sweep 24. For replay the command below stops there directly.
Repair with the eight adaptive cuts ended at sweep 16 with zero
changes under a 195-second CPU cap.

```sh
set -e
src="$PWD/research/2026-11-29-evening-palindrome/src"
base="$PWD/research/2026-12-12-adaptive-bins"
kp="$PWD/research/2026-12-12-keep3"
two="$PWD/research/2026-12-13-two-periods"
cd "$(mktemp -d)"
make_graph() {
  python3 -B "$src/generate-selective.py" "$1-orig" "$2" --memory "$3" --depth 4 \
    --spine 10 --grid 64 --width 155 --pitch 509/500 --shape-steps 12 >"$1.log"
  python3 -B "$src/bands-atomic.py" "$1-orig" "$1-atom"
  python3 -B "$src/add-balanced.py" "$1-atom" "$1" 3/2
}
patch -s -o old.cpp "$base/search.cpp" <"$kp/search.patch"
sed 's/n<=120/n<=140/' old.cpp >search.cpp
c++ -std=c++17 -O3 -I "$src" search.cpp -o search
old=38071eb3076031899cfc627e0dd4ed7251c415cb8504c50bcfdf58d45efb7a64
plum=08c18def1ef79f49e47cd26662069b558d18932b89d3524a99d8c9edd5d04046
sed "s/$old/$plum/" "$kp/lift.py" >lift.py
a=1313,3131,21312,31113121,12131113,21113121,12131112,11131213,31213111
bp=$a,31113122,22131113,311111312,213111113,111131212,212131111
make_graph plum "$bp" 2
make_graph bay "$bp,2111113121,1213111112" 2
python3 -B lift.py "$two" plum bay bay.seed >bay.lift
python3 -B "$base/cuts.py" bay.json 8 >bay.cuts
./search bay.dat bay.bin 1.018 155 8 0 24 .740 bay.seed >bay.s
./search bay.dat bay.fixed 1.018 155 8 0 45 .740 bay.cuts bay.bin.tmp >bay.repair
```

| Mask | Atoms | SHA-256 |
|---|---:|---|
| bay.seed | 150,733,170 | `3b7f9a04716ab8a96659a93048dbcbf7f3ff1161b62f4684be20e0998ff873b3` |
| bay.bin.tmp | 130,719,214 | `f0e3ddc98c4d98f398a9433e8b9effda86987fab2d6b03b4acedbe8aaf8840c6` |
| bay.fixed | 130,553,098 | `d1cd05621477e8001975fee2fa3339dc40b35ad2f6d369709cb31a230a3796e0` |

Encode the repaired bytes by `base64.encodebytes(lzma.compress(data, preset=6))`
and split every 48,000 bytes. The starting height for the entry
walk was 4.3438966801363. Start with ordered pairs from `11,12,13`
up to exchange. Retain pairs straddling the target and extend the
wider unrestricted ternary cylinder while both lengths are below
nine and the list has fewer than 32,000 items. Sort adopted runs
by decreasing upper endpoint and try the first 60 against the
noncentral check. Repeat from the farthest accepted endpoint.
The [recorded chain](chain.json) uses smaller rational subintervals.
Its independent replay checks the exact claims including both ends.

## Incomplete searches

The stronger change considered in #75 was tested in a reduced
language. The three extensions on the left of `1113121` are
`11113121`, `21113121` and `31113121`. Removing `1113121` itself
and its reverse therefore suffices for that ordinary constraint.
This may also restrict words at the ends of an arm. The run below
used the plum lift and a 125-second CPU limit. It stopped with
status 152 after sweep 19 at 45,215,212 atoms on 78 sides. Two
tentative entries were seen. Closure remains **UNKNOWN**.

```sh
make_graph oak 1313,3131,21312,31113122,22131113,311111312,213111113,1113121,1213111 2
python3 -B lift.py "$two" plum oak oak.seed >oak.lift
(ulimit -t 125; ./search oak.dat oak.bin 1.018 155 8 0 58 .695 oak.seed >oak.s)
```

Four unseeded screens reached the early stop fraction. These are
**UNKNOWN** for exact coverage, including the three aimed near 4.2.

```sh
target=1312,1313,2131,3131
strict=$target,111311,113111
make_graph open "$target" 2
make_graph strict "$strict" 2
make_graph four "$strict,32313,31323" 2
for t in open strict four; do
  (ulimit -t 55; ./search "$t.dat" "$t.bin" 1.018 155 8 0 48 .676 >"$t.s")
done
make_graph m3 131 3
(ulimit -t 126; ./search m3.dat m3.bin 1.018 155 8 0 43 .725 >m3.s)
```

| Graph | Sides | Last sweep | Atoms |
|---|---:|---:|---:|
| open | 24 | 10 | 3,527,854 |
| strict | 32 | 8 | 6,611,408 |
| four | 38 | 8 | 9,182,386 |
| m3 | 52 | 7 | 18,974,433 |

**Next question.** Can a selective ban containing the next
maximizing stem `1111111312111312` bring the guard below 4.34388
while preserving entry at the lower end? Another possibility is
to reuse the incomplete oak checkpoint for adaptive repair.
None of the interrupted searches bounds the spectra from outside.
