# Reproduction and bounded trials, 2026-12-13

Base Berstein `04e00d7e2742890bc601d1be4bbd15a62c608bcd`
([draft #76](https://github.com/K-Yamada-2002/Berstein/pull/76)).
The pinned submodule `3d149dc34f94e67fee0bd2a9a51642a9ba8fd537`
remained read-only. All runs were local. Only the [fixed replay](verify.py)
establishes the interval together with the [infinite argument](README.md).
For that result it suffices to replay the stored mask. The discovery
steps below are optional.

## The accepted language

The maximizing arm of #76 starts with `11111113`. Banning just its
shorter suffix opposite `121` led to the incomplete trial below.
Using all eight digits instead led to the accepted result. The
changed suffix contexts affect some extreme tails, so the seed
can differ from the previous mask even on old states. If either
endpoint of one side changes by more than $10^{-4}$ in the first
printed coordinate, initialize every cell using that side to full.
Otherwise copy the old mask. This shortcut only prepares a proposal.

The [previous discovery code](../2026-12-13-selective-pair/experiments.md)
can be used as follows. Start in the repository root on a little-endian
host with `patch`, Python 3.10+ and a C++17 compiler.

```sh
set -e
src="$PWD/research/2026-11-29-evening-palindrome/src"
base="$PWD/research/2026-12-12-adaptive-bins"
kp="$PWD/research/2026-12-12-keep3"
prev="$PWD/research/2026-12-13-selective-pair"
mov="$PWD/research/2026-12-13-moving-bands"
tr="$PWD/research/2026-12-13-successor-ranges/trials"
cd "$(mktemp -d)"
make_graph() {
  python3 -B "$src/generate-selective.py" "$1-orig" "$2" --memory 2 --depth 4 \
    --spine 10 --grid 64 --width 155 --pitch 509/500 --shape-steps 12 >"$1.log"
  python3 -B "$src/bands-atomic.py" "$1-orig" "$1-atom"
  python3 -B "$src/add-balanced.py" "$1-atom" "$1" 3/2
}
a=1313,3131,21312,31113121,12131113,21113121,12131112,11131213,31213111
bp=$a,31113122,22131113,311111312,213111113,111131212,212131111
bay=$bp,2111113121,1213111112
make_graph bay "$bay"
make_graph fir "$bay,311111113121,121311111113"
old=38071eb3076031899cfc627e0dd4ed7251c415cb8504c50bcfdf58d45efb7a64
last=d1cd05621477e8001975fee2fa3339dc40b35ad2f6d369709cb31a230a3796e0
sed "s/$old/$last/" "$kp/lift.py" >lift.py
python3 -B - <<'PY'
from pathlib import Path
s = Path("lift.py").read_text()
test = "max(abs(int(a.split()[0])-int(b.split()[0])) for a,b in zip(ends[j], new_ends[i])) > (1<<48)//10000"
Path("closer.py").write_text(s.replace("ends[j]!=new_ends[i]", test))
PY
python3 -B closer.py "$prev" bay fir fir.seed >fir.lift
patch -s -o old.cpp "$base/search.cpp" <"$kp/search.patch"
sed 's/n<=120/n<=144/' old.cpp >search.cpp
patch -s -o audit-closure.cpp "$src/audit-closure.cpp" <"$tr/side.patch"
c++ -O3 -std=c++17 search.cpp -o search
python3 -B "$base/cuts.py" fir.json 16 >fir.cuts16
./search fir.dat fir.pre 1.018 155 8 0 16 .737 fir.seed >fir.p
./search fir.dat fir.done 1.018 155 16 0 50 .769 fir.cuts16 fir.pre >fir.repair
```

The actual first pass continued for 24 sweeps under a 212-second
CPU cap. Its last eight sweeps lost another 118,128 atoms, with
18,455 cells still changing. The earlier checkpoint at sweep 16
was used for repair, so the commands stop directly there. The
repair pass under a 185-second CPU cap stopped normally at sweep
22 with zero changes. The optional shape factors in `side.patch`
are unused in this search. There are 26 reset side states.

| Mask | SHA-256 |
|---|---|
| Seed | `f066415d3eb89cc4ff231d62166bfb9ef3ddd8f88b496cdba6ba88063962ec3e` |
| Sweep 16 | `84f9f436a2c35969b64102d75ae0a2bf59730f208f7f04d56ef5e7346d92efcc` |
| Sweep 24, unused | `19cfe641797ecad5ea218486c7b6288e4cff54a4b1c8a2a97871a52e2e43a5d6` |
| Repaired | `b85c3bfffcfc83a54b2f5457acfd783d203cb5b7ca61d98275a8e1c0a7de67af` |

Store `base64.encodebytes(lzma.compress(raw, preset=6))` in chunks
of 48,000 bytes. The [one root](chain.json) is a subinterval of
one atom of the previous bottom entry in the new graph. Direct
projection suggests endpoints 4.34388676398 and 4.34389832734.
The replay checks the narrower rational claim. Its inputs and
[full output](verification.json) are independent of the exploratory
shape code. The verification driver derives from #76, with 19 bans,
144 sides, 16 ratio pieces and a temporary change of the error
parameter from `const std::string&` to `const char*` for literal
messages. The arithmetic is unchanged.

The exploratory priority queue of ordinary cylinders was interrupted
at depth 32. Depths 12 and 19 suggested two periods. The rational
radius-14 argument checks the actual bound without using the queue.

## The shorter cut is unresolved

Here the last two bans of #76 are replaced. The shorter words
already imply both. The geometry has 126 sides. The two separate
starting masks reset 41 and 27 sides respectively. The first
attempt used direct eight-piece repair and ended at the 180-second
CPU limit after sweep 5 (125,749,294 atoms). The second ran 25
sweeps before the 205-second cap. Repair from sweep 24 reached
16 sweeps before the 192-second cap. All three exited with status
152. To reconstruct just the used checkpoints run

```sh
make_graph ash "$bp,111113121,121311111"
python3 -B "$base/cuts.py" ash.json 8 >ash.cuts
python3 -B lift.py "$prev" bay ash ash.seed >ash.lift
python3 -B closer.py "$prev" bay ash ash.alt >ash.alt.lift
./search ash.dat ash.pre 1.018 155 8 0 24 .740 ash.alt >ash.p
./search ash.dat ash.save 1.018 155 8 0 8 .740 ash.cuts ash.pre >ash.repair
```

The initial direct command was `./search ash.dat ash.done 1.018 155 8 0 44 .736 ash.cuts ash.seed`.
The longer runs of the other two commands used 26 and 55 as their
sweep limits. The repair checkpoint at sweep 8 has SHA-256
`a45d3bd0e9734f4a4df174b943e4086c81fe68236e996dc71a3a181d825168fa`.
Between sweeps 8 and 16 the changed cell count grew from 4,204
to 132,777. We tried halving each parent shape and recomputing
the derivative bounds only for failed pieces.

```sh
python3 -B -c 'import json; print("\n".join(json.load(open("ash.json"))["ext"]))' >words
patch -s -o refine.cpp "$base/verify.cpp" <"$tr/split.patch"
c++ -O3 -std=c++17 -I "$tr" -DSEARCH refine.cpp -o split
./split ash.dat ash.cuts ash.save words 2 candidate >fast.log
```

An earlier version using exhaustive retries on the original box
before subdivision stopped at the 190-second cap without completing
one sweep. The greedy pilot stopped normally at its deletion limit
on pass 5 under a 150-second cap. The columns are pass, remaining
atoms, atoms tried on ratio pieces in uncached cells, retries,
atoms kept via the shape split, and atoms removed.

```text
1 120098022 257545 0 90 4444
2 120092641 8831 0 70 5381
3 120084203 14212 0 128 8438
4 120067753 26807 0 194 16450
5 120033976 55068 0 446 33777
```

The candidate background value 4.34389050883998450… would
give a further improvement if an entry and a closed family can be
certified. **UNKNOWN.** No table from this trial is in the figure.

## Range endpoints at 4.2

As an exploratory screen, represent the target by runs of consecutive
atoms and round inward after each sampled cover. The [pilot](trials/sample.cpp)
sorts moves by the product of two sampled widths. It tests only
a limited menu and finitely many parameters, in floating point.
In the final pilot the two bits selecting low or high shape endpoints
vary independently. The derivative is sampled at the corresponding
end. The within-bin phases are $10^{-8},1-10^{-8},1/2$.

```sh
make_graph three 131,32313,31323
c++ -std=c++17 -O3 -I "$src" "$tr/sample.cpp" -o sample
./sample three.dat >v28
```

The pilot uses half-width 66, pitch 1.043, up to 140 moves and
2048 atoms. At sweep 90 the table still changed on 35,165 of the
44,616 stored cells. It had 1,981,022 runs in total. The columns
give sweep, atoms, changed cells, runs and maximum runs in a cell.
The original display rounded each run down to a multiple of
$1/1024$. The saved version counts atoms directly.
Earlier tests used one or three bans.

| Bans | Half-width and pitch | Moves | Atoms | Sample and stop |
|---|---|---:|---|---|
| `131` | 80, 1.036 | 170 | 64 | Central, adjacent-bin and width-ratio screens emptied at 38, 12, 28 |
| `131` | 38, 1.079 | 110 | 256, 1024, 4096 | Central samples stopped changing at 17, 16, 18 |
| `131` | 90, 1.032 | 120 | 256, 1024 | Adjacent bins at the midpoint emptied at 18 and stopped changing at 24 respectively |
| `131` | 70, 1.04 | 90 | 1024 | Ratio phases stabilized with fixed shapes. Moving both shapes still changed at 54 |
| Three | 66, 1.043 | 140 | 2048 | Same comparison. Fixed shapes stabilized, moving shapes still changed at 49 |

The preliminary moving-shape samples held derivatives at the midpoint.
The final run uses all four shape corners with variable derivatives.
Neither stability nor emptiness in these pilots is a theorem.

A separate finite-tolerance test doubled the moving target grid
of [the previous projection](https://github.com/K-Yamada-2002/Berstein/blob/efb51a929c03c71fae419a16aa1c85601997d61c/research/2026-12-13-moving-bands/README.md).
The following commands rebuild the discovery program in its own
directory, using the original V1 header.

```sh
python3 -B "$base/cuts.py" three.json 2 >cuts2
mkdir levels-test
cd levels-test
for file in common.h find.cpp; do
  patch -s -o "$file" "$mov/$file" <"$tr/$file.patch"
done
c++ -std=c++17 -O3 -I "$src" find.cpp -o find
(ulimit -t 65; ./find ../three.dat ../cuts2 88 levels >lev.log)
```

The run ended with status 152 after level 38, with 7,957,120
candidate atoms at that level. There was no independent replay
or root projection. The earlier distance bound remains unchanged.

**Next question.** For the 182 [accessible side pieces](access.md),
can one make even a single positive-width row survive exact
successor verification by restricting the two shapes and allowing
the ratio cuts to vary with their widths? Neither an interior
interval nor a spectral gap at 4.2 follows from these trials.
