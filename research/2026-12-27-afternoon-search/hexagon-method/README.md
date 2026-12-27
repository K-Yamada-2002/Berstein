# Clipped fixed-child-ratio corner and direct two-arm action ablations (2026-12-27)

Compared the published [Lu–Tang, Lemma 4.2 and §5.2](https://hexagonmath.org/pdf/2612.07181v1#page=5) with the existing sparse-shape projector from commit 9c5b89cf327f0d89558193e5d9283b7f70c1d7c8. The external table itself was not reconstructed or executed. No new spectral interval.

The current code already allows both arms to be extended through its traversal of prefix pairs, without requiring an intermediate successful donor. It also conditions projected child-band intervals on the possible child-width ratio bin. The remaining difference is that existing conditioned projection bounds parent ratio from child widths over the entire shape box, while Lu–Tang fixes the pre-ordering child ratio λ, moves the ordered shape to a corner, clips the implied parent ratio to its original bin, and uses extrema at the two λ endpoints. Their Lemma 4.2 proves the justification. The patch changes the ratio bounds only for the upper and lower projection corners. Width enclosures in the corner are outward-rounded, both λ endpoints and reversed order handled as before. Source shape domains, child-bin enumeration and intersection of all possible donor rows remain unchanged. Existing local scan and independent fixed-capture audit exercise the same geometry but different donor handling. The direct-pair patch additionally visits all first digit pairs without the canonical intermediate order filter. Neither changes the alphabet or graph.

## Matched experiments

- Fixture from research/2026-12-26-shape-product: short21123, 42 states, chart SHA 49d7f76c85dcd61ff60abf624e15d5530f03e9852cc941fbc8f34acf36f3503d. Physical root row 26371, atom 81. A conditional band near 4.31174958–4.31176516, not a covered interval.
- G=1, S=16, depth=6, full initial [0,208] rows, 4096 queue pops. Baseline and new captures byte-identical SHA 0d8777c797c87710e066c1a8eb8f83d235788d4090b61a882cf24387202803b1. Both 22,466 local calls, 7,929 deleted atoms, 477 invalidations, 249,843 locally proved atoms, 211,024 missing, 1,898 pending rows, root live. Local capture replay independently passed 2,095/2,095 blocks (249,843 atoms) with each projector. Search runtimes 1.46/1.92 s concurrent, not a fair CPU benchmark.
- Frozen donor mask: remove same 7,929 deleted atoms. Deterministic sample 256 deleted target atoms + 128 captured positive bands. Baseline 128 pass, clipped 128 pass, direct-pair 128 pass. No rescue/loss.
- Refine only target grid 208→3328; donor bands and deleted intervals exactly multiplied by 16. Split deterministic sample of 64 old failed atoms into 1,024 subatoms. Baseline and clipped each 45 pass, no rescue/loss. Grid refinement itself found 45 locally supported subatoms; still not closure.
- Exact independent 4,000 rational configuration controls on chart-derived child maps: all clipped-corner inequalities pass. Relative to a conservative conditioned ratio computed using full-shape width enclosure (not necessarily as tight as the C++ span), 3,923 samples tighten strictly, 0 exceed one atom of the original grid, 628 exceed one fine-grid atom when summing the tightening of both endpoints. This checks concrete arithmetic and illustrates small margins, not a proof of general monotonicity.
- Positive regression: old independent shape-specific capture (271 blocks, 4,248 atoms) also passes patched audit.
- Negative regression: published depth-3 independent outer-hole checker confirms row 113756, atoms 18..22, all 4 fail full-band inclusion. Both search modes reject the root with lazy exact midpoint pruning on (row 7109, G4/S16, wide cell 3, narrow cell 0, atom 18). Without pruning and with optimistic full candidate table, a local pass is possible and meaningless: donor closure was not established.

## Reproduction

Copy the files from research/2026-12-26-shape-product into a separate working directory. Run its prepare-fixture.py with target fixture (script must run in original directory to locate chart modules), decode fixture.bin.xz.b64, build the two generators, then patch generated files:
```
python3 make_shape_audit.py
python3 make_shape_product.py
python3 patch_corner.py shape_audit_verify.cpp shape_product.cpp
g++ -O2 -std=c++17 shape_product_focus.cpp -o discovery
g++ -O2 -std=c++17 shape_product_audit.cpp -o audit
g++ -O2 -std=c++17 fixed_probe.cpp -o fixed_probe
export HAZEL_GEOMETRY_MASK="$PWD/fixture/geometry"
./discovery fixture/chart fixture/rows 1 16 6 26371 0 0 81 4096 600 base.bin
CLIPPED_CORNERS=1 ./discovery fixture/chart fixture/rows 1 16 6 26371 0 0 81 4096 600 clip.bin
./audit fixture/chart fixture/empty.rows base.bin 0
CLIPPED_CORNERS=1 ./audit fixture/chart fixture/empty.rows clip.bin 0
./fixed_probe fixture/chart fixture/rows 1 16 6 base.bin.deletions fixed-samples.txt 0
cp shape_product.cpp pair_product.cpp
patch pair_product.cpp < pair-direct.patch
g++ -O2 -std=c++17 pair_probe.cpp -o pair_probe
./pair_probe fixture/chart fixture/rows 1 16 6 base.bin.deletions fixed-samples.txt 0
python3 audit_corners.py fixture/chart
```
For finer target test replace third header field in chart by 3328, write 1,478,232 lines of '0 3328', multiply both atom endpoints in base.bin.deletions by 16, and pass these three new files to fixed_probe together with fine-samples. Search exit status 2 means unclosed candidate. All tests use only generated candidate data and fixed local proof receipts. No full table closure was found or claimed.
