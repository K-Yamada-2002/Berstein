# Replay

Work in a fresh extraction, from the r26 directory. C++17, GMP, Python 3. The bundled Linux binaries are for exact reproduction; sources are provided for independent rebuild (the baseline include path is relocated only). Use clean output filenames, not the archived evidence. All charts, seed bytes and receipts are bound by SHA256SUMS. Baseline source/chart hashes plus original search bindings are retained in the full archive. The source baseline is the 2026-12-26 checkpoint, with pinned R26 input hash recorded in the binding metadata. The packaged audits are independent of the discovery search.

```sh
mkdir -p replay
python3 -c "open('W80/empty','wb').write(b'\n'*718240);open('W160/empty','wb').write(b'\n'*1436480)"
# If using the text-only package, first decode each *.bin.b64 to *.bin:
find . -name '*.bin.b64' -exec sh -c 'base64 -d "$1" > "${1%.b64}"' sh {} \;
g++ -std=c++17 -O3 replay-tools/shape_product_audit.cpp -o replay/audit -lgmpxx -lgmp
g++ -std=c++17 -O3 alt-source/fixed-w-outer.cpp -o replay/screen8 -lgmpxx -lgmp
g++ -std=c++17 -O3 alt-source/fixed-w-outer-deep.cpp -o replay/screen10 -lgmpxx -lgmp
g++ -std=c++17 -O3 alt-source/fixed-w-outer-direct.cpp -o replay/screen12 -lgmpxx -lgmp
g++ -std=c++17 -O3 alt-source/rebind-incident.cpp -o replay/rebind -lgmpxx -lgmp
export HAZEL_GEOMETRY_MASK="$PWD/W80/geometry" SHAPE_AXIS_MODE=0
unset WAVE_SHAPE_MASK SHAPE_PARTITION PRODUCT_MIDPOINT PRODUCT_SAMPLES
seed=neutral-W80p2048-deep/seed8.bin
replay/audit W80/chart W80/empty "$seed" 0
python3 replay-tools/core_hsp.py "$seed"
replay/screen8 W80/chart W80/empty "$seed" 8 replay/d8.exclusions
cmp replay/d8.exclusions screen/fixedW/exclusions
python3 audit-fixed-w-outer-all.py W80/chart "$seed" replay/d8.exclusions
replay/screen10 W80/chart W80/empty "$seed" 10 replay/d10.exclusions 598375 598385
cmp replay/d10.exclusions screen/fixedW-deeper/depth10.exclusions
python3 audit-fixed-w-outer-selective.py W80/chart "$seed" screen/fixedW-deeper/depth10-sample32.exclusions
replay/screen12 W80/chart W80/empty "$seed" 12 replay/d12.exclusions 598379 598380
cmp replay/d12.exclusions screen/fixedW-deeper/depth12-direct.exclusions
python3 audit-fixed-w-outer-direct.py W80/chart "$seed" screen/fixedW-deeper/depth12-direct-sample32.exclusions
```

Independent targeted refinement replay (G2 shown; G4 analogous with W80-refine4/seed4.bin and G=4):

```sh
python3 refine-seed.py "$seed" W80/partition55-54 replay/g2.bin 2
cmp replay/g2.bin W80-refine/seed2.bin
python3 check-refine.py "$seed" W80/partition55-54 replay/g2.bin
SHAPE_PARTITION=W80/partition55-54 replay/audit W80/chart W80/empty replay/g2.bin 0
SHAPE_PARTITION=W80/partition55-54 replay/rebind W80/chart W80/empty replay/g2.bin replay/g2-rebound.bin 0
SHAPE_PARTITION=W80/partition55-54 replay/audit W80/chart W80/empty replay/g2-rebound.bin 0
python3 check-rebind-gc.py replay/g2.bin replay/g2-rebound.bin replay/g2-gc.bin
SHAPE_PARTITION=W80/partition55-54 replay/audit W80/chart W80/empty replay/g2-gc.bin 0
python3 replay-tools/core_hsp.py replay/g2-gc.bin
```

Depth8 all-exclusion independent checker is exhaustive for stated finite depth and points; depth10/12 independent check is limited to recorded samples. Outer screens require only a necessary condition, not a sufficient proof. The finite captures have empty cores; proof claims stop at conditional local coverage.
