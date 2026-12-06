# Reproduction kit for the December 5 exploratory scopes

The source bundle is a deterministic gzip tar archive encoded as Base64.
Concatenate its numbered parts, then decode and unpack in an empty scratch directory.
These sources contain no adopted proof bitmap.

```sh
cat kit/oriented-sources.tgz.b64.part-* | base64 -d > oriented-source-kit.tgz
echo '66ba3ffd99fbb368ff09df2dfc39b3bfc333c0d7ca8f08a5c7c154f061e91733  oriented-source-kit.tgz' | sha256sum -c
tar -xzf oriented-source-kit.tgz -C scratch
```
 Exact root checks with a permissive
or projected mask are only geometry checks.

Place a complete Berstein checkout at `repo/` within that scratch directory, or
make `repo` a symlink. Main 7b76e815972c9a1eca45f0bbe38c8147dcb451f1
contains the fixed atlas and independent guard/closure sources. The base search
source is the file `research/2026-12-03-2200/below-left-edge/search-kernel.cpp`
on PR #25. The kit contains precisely the retrieved source as `scope.cpp`; the
prior engine and experiment sources are not overwritten in the repository.

```sh
sha256sum -c SHA256SUMS
python3 make-literal-require.py
python3 prepare-cells.py
python3 rectangular.py
python3 geometry-menu.py rect.cpp rect-menu.cpp
g++ -O3 -std=c++17 -pthread rect-menu.cpp -o rect-menu
bash graph.sh donor 1313,21312,311131213,312131113,3131,131212131
cp donor/candidate.dat donor/full.dat; cp donor/candidate.json donor/full.json
```

The original R7 fixed family is independently checked by
`bash repo/research/2026-12-03-r7-closed/verify.sh`.
For the experimental donor preference, assemble and unpack the R7 release parts,
generate the same R7 product graph (`restrict-product.py ... split 3121213`) and
use the original pinned R7 bitmap. The release's SHA256 is
83cc1146dab7d0804b6614a05f18d0bc4724a1bcc2d18ab54df69960f1753b7b.
Preserve the exact filenames `donor/r7.dat`, `donor/r7.json`, `donor/r7.bin`
if using `project-r7.py`. Its output `donor/base-pref.bin` is a ranking mask,
not an adopted family. A zero preference mask is a valid cold baseline.

```sh
python3 project-r7.py
python3 oriented-product-multi.py donor/full donor/base-pref.bin directional-overlay.py o6 131113
python3 audit-directional-overlay.py donor/full o6/L
python3 audit-directional-overlay.py donor/full o6/R
python3 audit-oriented-assembly.py o6 o6/seed.bin
mkdir o6compact
cp o6/candidate.dat o6compact/
for mask in seed preference; do
  python3 rect-io.py o6/candidate pack o6/$mask.bin o6compact/$mask.bin
done
MIN_DEMAND=1 PREFER_BALANCE=1 RECT_ENTRY=1 python3 entry-oriented-rect.py \
  o6/candidate.dat o6/candidate.json 11133/12132,11133/12133 \
  4.37345 4.37347684 5 o6compact/seed.bin o6compact/entry.json yes
mv o6compact/entry.json.demand o6compact/demand.bin
LEFT_COUNT=54 SCOPE_THREADS=3 bash run-fresh.sh rect-menu o6compact fresh-output 650000
```

Search checkpoints bind to exact input graph, original availability, preference,
demand, and verifier variant. `stream-rect.cpp` and `rect-io.py` convert the
square adaptive layout to the mathematically identical active `54×64` rectangle.
`retarget.py` only adds still-alive demanded atoms to a same-chart checkpoint; it
does not provide closure. For sparse mapped continuation, first run the
make-dense / make-mapped-resume / make-csr-restore / make-cow-restore /
make-sparse-cow chain on scope.cpp and literal.cpp. In a separate directory
substitute the resulting sparse.cpp for literal.cpp, then run prepare-cells,
rectangular and optionally geometry-menu. Keep the original pinned sources.

The finite local-height and seam checks are independent of all adaptive runs.
For O6 the original proof uses the rational 4.372, not the sharper algebraic bulk
value. For symmetric or asymmetric language guards the finite window is checked
in chronological order, even if the two tail-coordinate sequences are indexed
outward. The final verifier accepts only an immutable fixed candidate table; an
outer-only cover, a necessary pruning pass, a geometrically valid entry or part
of a dependency trace cannot replace it.
