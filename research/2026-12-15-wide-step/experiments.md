# Parameters and limits, 2026-12-15

All paths below use Berstein `78a46a8a0e9f74c5421deb8c708e2a8c14d78ede`
(#87, based on main `9371d9efe35e464c959dea708b610be62da0c6a7`).
Pinned upstream `3d149dc34f94e67fee0bd2a9a51642a9ba8fd537` unchanged.
Local single-process trials. Only the [two short replay commands](README.md#replay)
are needed to check the claims. The interrupted trials below are UNKNOWN.

## Distance runs

The [driver](verify.py) specifies the full inputs, menus, guards, windows
and caps. Geometry uses memory 2, depth 4, spine 10, grid 64, width 155,
pitch 509/500, 12 shape iterations, balance 3/2 and two ratio subpieces.
Discovery used the moving-bands finder with the state count adjusted.
Exploratory limits were 52 levels for 24 states and 96 for 34 states
(upper round cap raised in that exploratory copy). The local C++ input
helper accepted literal error messages by pointer. CPU limits of 45 and
65 seconds ended both jobs with status 152, leaving levels 0–49 and
0–56 fully written, respectively. No extrapolation from later levels.
The last completed masks held 1,108,208 and 5,585,340 bits.
The generic checker was run on the saved files via

```sh
d=research/2026-12-15-wide-step
python3 -B "$d/verify.py" --tables work/widestep/lower.bin work/widestep/finite |
  diff -u "$d/verification.json" -
```

The scratch binaries are omitted. Regenerating from scratch with the
explicit final depths and standard input helper passed the same diff.

At first the lower trial used `112,113` paired with `12,132,133`.
A run starting at 4.28175 stalled near 4.322584759129267 even with
precision denominators 5 × 10¹¹ and 10¹² at intermediate depths.
The broader entry `11/12` works with ceiling 4.289. Switching to it at
4.29 and retaining just `112/12` below that point avoided the stall.
The upper menu was reduced from 51 tested entries to the six used.
Each final entry was rechecked at radius 19.

## Zero-error pilots

These steps recreate the exploratory inputs in a fresh directory.
They do not participate in the finite-distance proof.

```sh
r=$PWD/research
src=$r/2026-11-29-evening-palindrome/src
base=$r/2026-12-12-adaptive-bins
kp=$r/2026-12-12-keep3
pil=$r/2026-12-13-palindrome13/pilots
tr=$r/2026-12-13-successor-ranges/trials
old=$r/2026-12-14-left-guard-branches
prev=$r/2026-12-13-selective-pair
d=$r/2026-12-15-wide-step
cd "$(mktemp -d)"
patch -s -o search.cpp "$base/search.cpp" <"$kp/search.patch"
make_graph() {
  python3 -B "$src/generate-selective.py" "$1-orig" "$2" --memory 2 --depth 4 \
    --spine 10 --grid "$3" --width "$4" --pitch "$5" --shape-steps 12 >"$1.log"
  python3 -B "$6" "$1-orig" "$1-atom"
  python3 -B "$src/add-balanced.py" "$1-atom" "$1" 3/2
}
patch -s -o s128.cpp search.cpp <"$pil/search128.patch"
c++ -std=c++17 -O3 -I "$src" s128.cpp -o s128
sed 's/len(K)<=65/len(K)<=129/' "$src/bands-atomic.py" >atoms.py
make_graph five 1313,3131,21312,111312,213111 128 214 1013/1000 atoms.py
(ulimit -t 65; ./s128 five.dat five.bin 1.013 214 8 0 40 .735 >five.s)
```

At sweep 16 the 128-atom pilot had 24,647,357 bits and 198,042
changing cells. Interrupted with status 152. Checkpoint SHA-256
`9b08d08c21241dab2a328d693d5bce2a738e045db3437c8d005d152dc41b4a14`.

For the 17-word candidate, transfer the #77 mask as a heuristic seed,
resetting 63 side labels whose extremal coordinates move by over 1/10000.
The following stops at the checkpoint actually used by the diagnostic.
The exploratory run requested 14 sweeps with a 120 CPU-second limit,
ending at status 152 after sweep 10 with 120,250,119 bits and 384,299
changing cells.

```sh
bay=$(python3 -B -c 'import json,sys; print(",".join(json.load(open(sys.argv[1]))["base"]))' "$r/2026-12-15-sharp-frontier/cuts.json")
ridge=$(python3 -B -c 'import json,sys; print(",".join(json.load(open(sys.argv[1]))["bans"]))' "$d/ridge.json")
make_graph bay "$bay" 64 155 509/500 "$src/bands-atomic.py"
make_graph ridge "$ridge" 64 155 509/500 "$src/bands-atomic.py"
sed 's/38071eb3076031899cfc627e0dd4ed7251c415cb8504c50bcfdf58d45efb7a64/d1cd05621477e8001975fee2fa3339dc40b35ad2f6d369709cb31a230a3796e0/; s/ends\[j\]!=new_ends\[i\]/max(abs(int(a.split()[0])-int(b.split()[0])) for a,b in zip(ends[j], new_ends[i])) > (1<<48)\/\/10000/' "$kp/lift.py" >lift.py
python3 -B lift.py "$prev" bay ridge ridge.seed
sed 's/n<=120/n<=125/' search.cpp >ridge.cpp
python3 -B "$old/compact.py" ridge.cpp >compact.cpp
sed 's/bool condition, const std::string\& message/bool condition, const char* message/' "$src/audit-closure.cpp" >audit-closure.cpp
c++ -std=c++17 -O3 compact.cpp -o compact
./compact ridge.dat ridge.pre 1.018 155 8 0 8 .738 ridge.seed >ridge.p
python3 -B "$base/cuts.py" ridge.json 16 >ridge.cuts
python3 -B "$old/reachable.py" "$base/verify.cpp" >reachable.cpp
c++ -std=c++17 -O3 reachable.cpp -o reachable
./reachable ridge.dat ridge.cuts ridge.pre.tmp 7290 -34 18 75000 local.bin
./reachable ridge.dat ridge.cuts ridge.pre.tmp 7290 -34 18 75000 local.bin 6
python3 -B "$old/point-outer.py" ridge.dat ridge.pre.tmp ridge.cuts 291 -5 0 4 --parts 1 --degree 6
mkdir -p probe
patch -s -o probe/audit-closure.cpp "$src/audit-closure.cpp" <"$tr/side.patch"
patch -s -o probe/refine.cpp "$base/verify.cpp" <"$tr/split.patch"
python3 -B "$old/cell-probe.py" probe/refine.cpp >probe/test.cpp
c++ -std=c++17 -O3 -I "$tr" probe/test.cpp -o probe/test
python3 -B -c 'import json; print("\n".join(json.load(open("ridge.json"))["ext"]))' >ridge.words
for k in 2 4 8; do
  ./probe/test ridge.dat ridge.cuts ridge.pre.tmp ridge.words 291 -5 0 4 0 "$k"
done
```

SHA-256 of ridge.dat and ridge.pre.tmp respectively

```text
bed6cacbac97e5c4bba454b03af0acadfecf3c66fa9508d3e48050bd7d2a41c8
fadc4bb15c977a8655d74ed63012c1edbe3d5436c3e03692f1ce7ce40b1fa5b2
```

Both traversals return 2 on geometry 291, bin −5, slice 0 of 16,
atom 4 (mask 16), after 127 rows with 727 enqueued. Adding 2,672
moves of total length at most six did not repair it. The outward
test found no hole at its twelve samples. Shape subdivision covers
2/4, 8/16, 40/64 tiles. At 8×8 the first three left strips fail
for every right strip. Splitting only the left shape into 32 pieces
covers the last 21. None of these tests establishes an obstruction.

Logging the pair IDs and child bins at the call to `adopt` in
`check_chain` gives the following relevant dependencies before reflection.
The last column is a half-open range of zero-based atom indices.

| Parent geometry, bin | Extensions | Child side IDs | Bins | Atoms |
|---|---|---|---|---|
| 7290, −34 | 11 / empty | 2, 40 | 74, 75 | [18,60) |
| 5002, −75 | 11 / empty | 58, 2 | 34, 35 | [17,62) |
| 5002, −75 | 2 / empty | 41, 2 | 3, 4 | [4,46) |

The [literal-prefix check](ridge.py) bypasses this particular request.
Even the separate diagnostic `./reachable ridge.dat ridge.cuts ridge.pre.tmp 291 -4 4 3000 local.bin`
hits a later failure at geometry 348, bin −72, slice 0, atom 61
after 431 rows. No certified closed family was obtained.
