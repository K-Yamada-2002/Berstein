# Search record, 2026-12-13

Base Berstein `06ceeddd8e9bced964ae97d44f382a86d12da8ac`
([draft #77](https://github.com/K-Yamada-2002/Berstein/pull/77)).
The pinned upstream `3d149dc34f94e67fee0bd2a9a51642a9ba8fd537`
stayed read-only. These were bounded local runs. For the accepted
inclusion use the [fixed replay and infinite argument](README.md)
alone. Discovery is optional.

## Shortening one end of the last reversed pair

Use the [previous commands](../2026-12-13-successor-ranges/experiments.md#the-accepted-language)
in a temporary directory up through `make_graph fir`, setting
`w="$PWD/research/2026-12-13-successor-ranges"` and
`here="$PWD/research/2026-12-13-reachable-covers"` in the repository
root before changing directory. The previous `bay` graph is unnecessary
for this first calculation. The lift reads the previous fixed table,
resets sides with significant endpoint changes as before, and copies
the remaining cells. It proposes a mask only.

```sh
make_graph pine "$bay,11111113121,12131111111"
old=38071eb3076031899cfc627e0dd4ed7251c415cb8504c50bcfdf58d45efb7a64
last=b85c3bfffcfc83a54b2f5457acfd783d203cb5b7ca61d98275a8e1c0a7de67af
sed "s/$old/$last/" "$kp/lift.py" >lift.py
python3 -B - <<'PY'
from pathlib import Path
s = Path("lift.py").read_text()
test = "max(abs(int(a.split()[0])-int(b.split()[0])) for a,b in zip(ends[j], new_ends[i])) > (1<<48)//10000"
Path("closer.py").write_text(s.replace("ends[j]!=new_ends[i]", test))
PY
python3 -B closer.py "$w" fir pine pine.seed >pine.lift
patch -s -o old.cpp "$base/search.cpp" <"$kp/search.patch"
sed 's/n<=120/n<=144/' old.cpp >search.cpp
patch -s -o audit-closure.cpp "$src/audit-closure.cpp" <"$tr/side.patch"
c++ -O3 -std=c++17 search.cpp -o search
python3 -B "$base/cuts.py" pine.json 16 >pine.cuts
./search pine.dat pine.pre 1.018 155 8 0 16 .740 pine.seed >pine.p
./search pine.dat pine.done 1.018 155 16 0 49 .757 pine.cuts pine.pre >pine.repair
```

24 side states were reset. Both stages completed under CPU limits
of 205 and 188 seconds. The first ended after 16 sweeps with
153,072,600 atoms, the second after 26 with no changes. The
stopping fraction in the first command is immaterial through sweep 16.

| File | SHA-256 |
|---|---|
| pine.seed | `436d33fde800cbf29f926d489bb3a421a42340b1507bb7870726c963782b4666` |
| pine.pre | `e1a6b9e91c57c44cbd034187ab713cc883a6bae8cbed43c4acfc0ab1defc6bd0` |
| pine.done | `1f5dbb880e5f09482dcaa61dadfb86c871064de8b9990b386416149b3f462f7c` |

The final bytes are stored using `base64.encodebytes(lzma.compress(raw, preset=6))`
in 48,000-byte parts. Use the old root pair, bin and atom.
The new geometry is 6984. The [rational chain](chain.json) starts
below the new background value. Windows of radii 11 and 12 still
gave 34 and 18 different pairs of ten-digit prefixes, respectively.
Radius 13 gives two, exchanged by reflection. The
[fixed replay](verify.py) completed with the [recorded results](verification.json).

## Unresolved variants

A further one-digit cut gives 136 sides, 29 resets. The first
run reached 12 sweeps with 141,285,781 atoms under a 166-second
CPU limit. The second stopped at the 220-second limit (exit 152)
after 29 sweeps with 139,566,861 atoms. Changed cells reached a
minimum of 3,725 at sweep 21 and rose to 212,060.

```sh
make_graph yew "$bay,1111113121,1213111111"
python3 -B closer.py "$w" fir yew yew.seed >yew.lift
python3 -B "$base/cuts.py" yew.json 16 >yew.cuts
./search yew.dat yew.pre 1.018 155 8 0 12 .740 yew.seed >yew.p
./search yew.dat yew.done 1.018 155 16 0 48 .752 yew.cuts yew.pre >yew.repair
```

For the shorter `ash` pair reuse the
[earlier checkpoint and cuts](../2026-12-13-successor-ranges/experiments.md#the-shorter-cut-is-unresolved)
with SHA-256 `a45d3bd0e9734f4a4df174b943e4086c81fe68236e996dc71a3a181d825168fa`
for `ash.save`. Prepare `oak.bin.tmp` by stopping the
[oak search](../2026-12-13-selective-pair/experiments.md#incomplete-searches)
at sweep 16 (SHA-256 `616b702a98dfed2831b0d335faf974a91d870f853dbee55dcd07d30d13cdad95`).
Rebuild `open.dat` as in the same reference. Use separate directories
for those earlier recipes to avoid overwriting `lift.py`.
The following optional patches produce only exploratory programs.

```sh
sed 's/bool condition, const std::string\& message/bool condition, const char* message/' \
  "$src/audit-closure.cpp" >audit-closure.cpp
for file in deeper half; do
  patch -s -o "$file.cpp" "$base/verify.cpp" <"$here/trials/$file.patch"
done
patch -s -o wide.cpp search.cpp <"$here/trials/wide.patch"
c++ -O3 -std=c++17 deeper.cpp -o deeper
c++ -O3 -std=c++17 -DSEARCH half.cpp -o half
c++ -O3 -std=c++17 wide.cpp -o wide
python3 -B "$base/cuts.py" ash.json 16 >ash.cuts16
python3 -B - <<'PY'
from pathlib import Path
table = [sum(((b >> j) & 1)*3 << (2*j) for j in range(8)).to_bytes(2,"little")
         for b in range(256)]
for name,out in [("ash.save","ash128.seed"),("oak.bin.tmp","oak.plus")]:
    with open(name,"rb") as f, open(out,"wb") as g:
        while t := f.read(32768):
            t = b"".join(table[v] for v in t)
            if name == "ash.save":
                g.write(t)
                continue
            for i in range(0,len(t),16):
                w = int.from_bytes(t[i:i+16],"little")
                g.write(((w | w>>1 | w<<1) % (1<<128)).to_bytes(16,"little"))
PY
./deeper ash.dat ash.cuts16 ash.save 6 ash6.done
./half ash.dat ash.cuts ash128.seed ash128.done
./wide open.dat open.w 1.018 155 4 0 50 .62
./wide oak.dat oak.w 1.018 155 4 0 48 .731 oak.plus
```

| Trial | CPU cap, seconds | Last sweep | Atoms | Reason for stopping |
|---|---:|---:|---:|---|
| 2,672 extra nonempty pairs of lengths at most 4 each, sum at most 6, on failed slices | 155 | 5 | 120,045,108 | 24,938 deletions exceeded 24,000 |
| 128 target atoms, duplicating every seed bit | 160 | 6 | 240,064,434 | 68,070 deletions exceeded 44,000 |
| 128 atoms, `open` from full | 32 | 10 | 8,423,828 | CPU limit, 87,272 changed cells |
| 128 atoms, `oak` with one extra half-atom either way inside each cell | 158 | 15 | 94,109,202 | CPU limit, 461,018 changed cells |

All four and `yew` are **UNKNOWN** for inclusion. They give no
exclusion of points in the spectra.

## Calculations at 4.2

The [reproduction commands](README.md#reproduction) for `atlas`,
`blocks` and `fiber` all completed with matching output. The grid
uses pitch 509/500 and the previous eight shape cuts as a resolution
reference. The six-return test checks a fixed output radius of
$10^{-3}$ and brackets the input radius on a $10^{-12}$ grid.
The fiber calculation uses exact integral matrices, total length
12 for the two language tests, five further history digits, weights
at scale $10^9$ and up to 500 vector iterations. Preliminary
floating iterations suggested the exponents. With four history
digits the upper test at 0.416 for the three bans was inconclusive
after 500 iterations. With five digits all four strict tests pass.
Only the final integer inequalities are used.

**Next question.** Can a finite collection of boxes in the three
coordinates of [the new test](atlas.md) cover itself by legal
successors, allowing moves that leave the exact return equation?
It is enough to find such boxes anywhere in the three-ban graph.
No need to enforce a margin at every landing. For the interval
search the shorter `yew` cut still lacks a closed table.
